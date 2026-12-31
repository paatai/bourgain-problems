*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) that knew only three statements, now called Claims A, B and C (they are in Section 0.1), and no text of this series. It was asked not to open this repository or other unpublished texts on the question, and it reports that it did not. Its Theorem 1 corresponds to Theorem 19 of `NOTE-PART-10B.md`, its Theorems 2 and 3 to Theorem 21 there (for smooth initial values), and its Corollary 5 to Corollaries 19.1 and 21.1. Its Theorem 4 is the strict concavity of the KdV Hamiltonian at the actions of the potentials in $`H^1`$; so Part 10A is not used. For finitely many open gaps the proof of Theorem 4 is the same argument as in Part 10A, found independently; the passage to infinitely many open gaps is different. Theorem 20 of `NOTE-PART-10B.md`, on general perturbations, is not stated here. Three other AI agents audited it, each of them a part: the first one Sections 0, 1, 3.1 to 3.3, 5, 6 and 7 (`AUDIT-INDEPENDENT-PROOF-PART-10B-1.md`); the second one Section 2 and Section 3.4 with Remarks 3.2 and 3.3 (`AUDIT-INDEPENDENT-PROOF-PART-10B-2.md`); the third one Section 4 (Theorem 4) and the sentences on it in Sections 0, 5 and 6 (`AUDIT-INDEPENDENT-PROOF-PART-10B-3.md`). The first auditor found no gap and no error in any proof; its verdict is "valid" on Theorem 1, on Corollary 5 and on Sections 3.1 to 3.3 and 7, and "valid with minor fixes" on the remark in Section 0, on Sections 5 and 6 and on its part as a whole. The findings concern credits, the description of earlier results and the wording. The second auditor found no error and no gap; its verdict on every item and on its part as a whole is "valid", and its six remarks concern the wording. The third auditor found no gap and no wrong statement, formula, sign or constant in Section 4; its verdict is "valid" on Theorem 4, on both lemmas, on Proposition 4.3 and on 4.4, and "valid with minor fixes" on one definition in 4.1 (two words), on the sentences on Theorem 4 in Sections 5 and 6 and on its part as a whole. The findings concern credits and wording. After the audits its author carried out all findings of the three reports. No theorem, no constant and no step of a proof was changed. The statements which the author was given are written out now (Section 0.1). Theorem 4 says what the second derivative means, because the set of these actions has no interior points. The reasons in the proof of Lemma 2.3 and for the property (P1) in Proposition 2.6 are written out, and some definitions and remarks are more exact. Section 6 now says what was known for finitely many open gaps and from whom the tools of Proposition 4.3 come (I. M. Krichever, R. F. Bikbaev, C. D. Levermore), describes earlier stability results more completely, and compares the text with Parts 10A and 10B. Nobody audited these changes. The first report contains a second proof of Theorem 1, with limit measures, and the second report one of Proposition 2.6, from the Lax pair of the Benjamin–Ono equation (Section 4 of each report). The third report contains second derivations of the formula (4.6), of the bound $`r_n\le-12m_n`$ and of the case of equality in 4.4 (c) (its Section 4). The author of the text read all of them and has no objection; nobody audited them. The programs are in the folder `checks/part-10B-second`. For one open gap there is equality in $`r_n\le-12\,m_n`$ (Proposition 4.3), and the program `check_finite_gap.py` prints "False" for this case because of rounding. The division into two files and the way in which the formulas are written are for the display on GitHub. The audit reports refer to the audited version (72036 bytes, sha256 `6c5587a14833d03066db8c660a9c16b3a456381179fe378769a17af5932a5260`); the published text is the corrected version of its author (86673 bytes, sha256 `073286a71f03ec257609d7c93d71128ef2fc5efd84cbbe5296edf02ce70bfc31`, before the division into two files). The text is unrefereed, and no human has checked it.*

# Stability of all actions beyond the trivial time: Hamiltonian systems with infinitely many degrees of freedom, perturbed KdV and Benjamin–Ono

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore Section 4 is in a second file. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 0. Statements, notation and results | this file |
| 1. Proof of Theorem 1 | this file |
| 2. The perturbed equations: solutions and Sobolev norms | this file |
| 3. Passage to system (1). Proof of Theorems 2 and 3 | this file |
| 4. Strict concavity of the KdV Hamiltonian. Proof of Theorem 4 | [`INDEPENDENT-PROOF-PART-10B-2.md`](INDEPENDENT-PROOF-PART-10B-2.md) |
| 5. What this does and does not settle | this file |
| 6. What is new and what is due to others | this file |
| 7. Sources | this file |
| 8. Steps that deserve special attention | this file |

31 December 2026. This text was written by an AI agent that was given only the statements in Section 0.1, without the other proof of them (Part 10B, see Section 6).

**Status.** Claims A, B and C of Section 0.1 are true as stated. The strict concavity (SC) of the KdV Hamiltonian is proved too (Theorem 4), so Claim B holds without an extra assumption.

## 0. Statements, notation and results

**0.1. The statements.** For real $`s`$ let $`h_s`$ be the space of complex sequences $`z=(z_n)_{n\ge1}`$ with $`|z|_s^2=\sum n^{2s}|z_n|^2<\infty`$. The numbers $`I_n(z)=|z_n|^2`$ are the actions, and $`I(z)=(I_n(z))_{n\ge1}`$. For a real sequence $`\xi`$ let $`R^\xi_tz=(e^{-it\xi_n}z_n)`$. Fix $`s>s'\ge0`$ and $`R>0`$, and let $`B=\{z:|z|_s\le R\}`$. On $`B`$ the norm $`|\cdot|_{s'}`$ gives the weak topology of $`h_s`$, and $`B`$ is compact. Let $`E`$ be the space of real sequences $`h`$ with $`|h|_E=\sum n^{2s'}|h_n|<\infty`$, $`E^*`$ its dual (the real sequences $`\xi`$ with $`\sup_nn^{-2s'}|\xi_n|<\infty`$), $`\langle\xi,h\rangle=\sum\xi_nh_n`$, and $`K=I(B)`$, a compact convex subset of $`E`$.

(H1) $`\omega_n(I)=\lambda_n+\Omega_n(I)`$, where the $`\lambda_n`$ are arbitrary real numbers and $`\Omega=(\Omega_n)`$ is a $`C^1`$ map from a neighbourhood of $`K`$ in $`E`$ to $`E^*`$. Let $`A(I)=D\Omega(I):E\to E^*`$.

(H2) (strict convexity or concavity) If $`I\in K`$, $`h\in E`$, $`h\ne0`$, and $`h_n=0`$ for all $`n`$ with $`I_n=0`$, then $`\langle A(I)h,h\rangle\ne0`$.

(H3) $`X=(X_n):B\to h_{s'}`$ is continuous for $`|\cdot|_{s'}`$, and there is a function $`F:B\toℝ`$, continuous for $`|\cdot|_{s'}`$, such that for all $`z\in B`$ and all $`\xi\in E^*`$
```math
F(R^\xi_1z)-F(z)=-\int_0^1\sum_n\xi_ng_n(R^\xi_rz)\,dr,\qquad g_n(z)=2\,\mathrm{Re}\big(\bar z_nX_n(z)\big).
```
So $`F`$ is the Hamiltonian of the perturbation: the formula holds if $`X_n=-i\,\partial F/\partial\bar z_n`$.

For $`\varepsilon>0`$ consider the system
```math
z_n'=-i\omega_n(I(z))z_n+\varepsilon X_n(z),\qquad n=1,2,\dots\qquad(1)
```
A solution on $`[0,T]`$ is a map $`z:[0,T]\to B`$ whose coordinates are $`C^1`$ and satisfy (1). So only solutions that stay in $`B`$ are considered. Since $`|I'|_E\le C\varepsilon`$, the actions can hardly change before the time $`1/\varepsilon`$, the trivial time.

**Claim A.** Under (H1), (H2), (H3): for all $`T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ every solution $`z:[0,T]\to B`$ of (1) with $`T\le T_0/\varepsilon`$ satisfies $`\sum n^{2s'}|I_n(z(t))-I_n(z(0))|\le\delta`$ for $`0\le t\le T`$.

**Claim B.** Consider the KdV equation on the circle $`𝕋=ℝ/ℤ`$ with a local perturbation,
```math
u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\big(f(x,u)\big),\qquad f\in C^\infty(𝕋\timesℝ)\ \text{real}
```
(on the right stands the total derivative of $`x\mapsto f(x,u(t,x))`$). For all integers $`p\ge3`$ and all $`R,T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and every real $`u_0\in C^\infty(𝕋)`$ with mean value 0 and $`\|u_0\|_{H^p}\le R`$ the solution with $`u(0)=u_0`$ exists for $`0\le t\le T_0/\varepsilon`$, and $`\sum n\,|I_n(u(t))-I_n(u_0)|\le\delta`$ there. Here $`I_n`$, $`n\ge1`$, are the KdV actions (see 3.1). The following may be assumed in Claim B (it is proved below, Theorem 4):

(SC) The KdV Hamiltonian, as a function of the actions, is strictly concave on the actions of the potentials in $`H^1`$, in the sense of (H2).

**Claim C.** The same as Claim B for the Benjamin–Ono equation on the circle $`ℝ/2\piℤ`$, $`u_t=ℋ\partial_x^2u-\partial_x(u^2)+\varepsilon\,\partial_x\big(f(x,u)\big)`$ ($`ℋ`$ the Hilbert transform), with the actions of Gérard, Kappeler and Topalov (see 3.1), for data bounded in $`H^p`$ with some integer $`p`$.

**0.2. Notation and results.**

$`T^\infty=(ℝ/2\piℤ)^{ℕ}`$ with the product topology is a compact metrizable group. It acts by $`\theta\cdot z=(e^{-i\theta_n}z_n)`$, so $`R^\xi_tz=[t\xi]\cdot z`$, where $`[\,\cdot\,]`$ is the projection $`ℝ^{ℕ}\to T^\infty`$. $`ℤ^{(\infty)}`$ is the set of integer sequences with finitely many non-zero entries. $`\langle\xi,h\rangle=\sum\xi_nh_n`$. For $`\beta\ge0`$ let $`E_\beta`$ be the space of real sequences with $`|h|_{E_\beta}=\sum n^\beta|h_n|<\infty`$, and $`E_\beta^+=\{I\in E_\beta:I_n\ge0\ \forall n\}`$. The space $`E`$ of 0.1 is $`E_{2s'}`$.

**Theorem 1 (contains Claim A).** Let $`s'\ge0`$, $`E=E_{2s'}`$. Let $`B\subset h_{s'}`$ be non-empty, compact in $`h_{s'}`$, and invariant under all rotations $`z\mapsto\theta\cdot z`$, $`\theta\in T^\infty`$. Put $`K=I(B)`$ and assume (H1), (H2), (H3) for this $`B`$. Then for all $`T_0,\delta>0`$ there is $`\varepsilon_0>0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ every solution $`z:[0,T]\to B`$ of (1) with $`T\le T_0/\varepsilon`$ satisfies
```math
|I(z(t))-I(z(0))|_E\le\delta\qquad(0\le t\le T).
```
Instead of (H2) the following weaker condition suffices.
(H2′) If $`I\in K`$, $`h_n=0`$ for all $`n`$ with $`I_n=0`$, $`h`$ lies in the closed linear span in $`E`$ of $`M(I)=\{k\inℤ^{(\infty)}:k\cdot\omega(I)=0\}`$, and $`\langle A(I)h,h\rangle=0`$, then $`h=0`$.

The ball $`\{|z|_s\le R\}`$, $`s>s'`$, is such a set $`B`$, so Claim A is true. The number $`\varepsilon_0`$ depends only on $`B,\omega,X,T_0,\delta`$.

*Idea.* If the claim fails, rescale time by $`\varepsilon`$ and pass to a limit curve $`J(\tau)`$ of the actions. It is Lipschitz in $`E`$, so it has a derivative $`h=J'(\tau)`$ at almost every $`\tau`$. Averaging over the closure of the orbit of the linear flow with frequency $`\omega(J(\tau))`$, together with the Hamiltonian character (H3) of the perturbation, shows that $`h`$ lies in the closed span of the resonances of $`\omega(J(\tau))`$. There are only countably many possible resonances, so at almost every $`\tau`$ each resonance that is present is preserved to first order: $`\langle A(J)h,k\rangle=0`$. Both facts give $`\langle A(J)h,h\rangle=0`$, so $`h=0`$ by (H2), and $`J`$ is constant. No small divisors and no rate enter.

**Theorem 2 (contains Claim B; (SC) is not assumed).** Let $`f\in C^\infty(𝕋\timesℝ)`$ be real, $`𝕋=ℝ/ℤ`$, let $`p\ge3`$ be an integer and $`R,T_0,\delta>0`$. There are $`\varepsilon_0=\varepsilon_0(p,f,R,T_0,\delta)>0`$ and $`R'=R'(p,f,R,T_0)`$ such that for $`0<\varepsilon\le\varepsilon_0`$ and every real $`u_0\in C^\infty(𝕋)`$ with mean value 0 and $`\|u_0\|_{H^p}\le R`$ the solution of
```math
u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\big(f(x,u)\big),\qquad u(0)=u_0,
```
exists (and is smooth) for $`0\le t\le T_0/\varepsilon`$, and there $`\|u(t)\|_{H^p}\le R'`$ and
```math
\sum_{n\ge1}n^{2p-1}\,|I_n(u(t))-I_n(u_0)|\le\delta .
```

**Theorem 3 (contains Claim C, for every integer $`p\ge3`$).** The same statement holds for $`u_t=ℋ\partial_x^2u-\partial_x(u^2)+\varepsilon\,\partial_x\big(f(x,u)\big)`$ on $`ℝ/2\piℤ`$ ($`ℋ`$ the Hilbert transform, $`ℋe^{inx}=-i\,\mathrm{sign}(n)e^{inx}`$, as in [GK]) with the actions $`I_n=\gamma_n=|\zeta_n|^2`$ of Gérard, Kappeler and Topalov.

**Theorem 4 (this is (SC)).** The KdV Hamiltonian $`\int_0^1(\frac12u_x^2+u^3)dx`$, as a function $`H`$ of the actions, is real analytic in a neighbourhood of $`E_3^+`$ in $`E_3`$, and $`E_3^+`$ is the set of the actions of all mean-zero potentials in $`H^1`$. Here $`d^2H(I)[h,h]`$ is the second derivative of $`\tau\mapsto H(I+\tau h)`$ at $`\tau=0`$ for this analytic function $`H`$, which is determined near $`E_3^+`$ by its values on $`E_3^+`$ (step (v) of the proof of Lemma 4.1). If $`I\in E_3^+`$, $`h\in E_3`$, $`h\ne0`$, and $`h_n=0`$ whenever $`I_n=0`$, then
```math
d^2H(I)[h,h]<0 .
```
In particular $`H`$ is strictly concave on the convex set $`E_3^+`$: if $`I\ne I'`$ are in $`E_3^+`$, then for $`0<t<1`$ the direction $`h=I'-I`$ vanishes where $`(1-t)I+tI'`$ vanishes, so $`t\mapsto H((1-t)I+tI')`$ has a negative second derivative.

**Corollary 5 (longer times).** In Theorems 1, 2, 3 there are functions $`T_*(\varepsilon)\to\infty`$ and $`\delta_*(\varepsilon)\to0`$ $`(\varepsilon\to0)`$, depending on the data of the theorem but not on the solution, such that the conclusion holds up to the time $`T_*(\varepsilon)/\varepsilon`$ with $`\delta_*(\varepsilon)`$ in place of $`\delta`$ (in Theorems 2, 3 the bound $`R'`$ then depends on $`T_*(\varepsilon)`$).
*Proof.* Let $`\varepsilon_k`$ be the $`\varepsilon_0`$ that belongs to $`T_0=k`$, $`\delta=1/k`$. We may take $`\varepsilon_k`$ strictly decreasing to 0. For $`0<\varepsilon\le\varepsilon_1`$ put $`T_*(\varepsilon)=k`$, $`\delta_*(\varepsilon)=1/k`$ if $`\varepsilon_{k+1}<\varepsilon\le\varepsilon_k`$. ∎

**Remark (injectivity of $`A(I)`$ is not enough).** The example is Nekhoroshev's, see Section 6. Let $`\omega_1=I_1`$, $`\omega_2=-I_2`$, $`\omega_n=I_n`$ for $`n\ge3`$, and $`F=2\,\mathrm{Re}(z_1z_2)`$, so $`X_1=-i\bar z_2`$, $`X_2=-i\bar z_1`$, $`X_n=0`$ for $`n\ge3`$. (H1) (here $`s'\ge0`$ is used) and (H3) hold, and $`A(I)h=(h_1,-h_2,h_3,h_4,\dots)`$ is injective; but (H2) fails for $`h=(1,1,0,\dots)`$. (H2′) fails too: where $`I_1=I_2>0`$, $`k=(1,1,0,\dots)\in M(I)`$ and $`\langle A(I)k,k\rangle=0`$. If $`|z_1(0)|=|z_2(0)|>0`$, $`z_1z_2=-i|z_1|^2`$ at $`t=0`$ and $`z_n(0)=0`$ for $`n\ge3`$, these relations persist and $`I_1(t)=I_2(t)=e^{2\varepsilon t}I_1(0)`$: with $`w=z_1z_2`$ one has $`w'=-i(I_1-I_2)w-i\varepsilon(I_1+I_2)`$ and $`I_1'=I_2'=2\varepsilon\,\mathrm{Re}(-i\bar w)`$. If $`(1+2^{2s})e^{2T_0}I_1(0)\le R^2`$, the solution stays in the ball $`B`$ up to the time $`T_0/\varepsilon`$. So the conclusion of Claim A fails at times of order $`1/\varepsilon`$.

## 1. Proof of Theorem 1

Put $`w_n=n^{2s'}`$ and $`|\xi|_{E^*}=\sup_n|\xi_n|/w_n`$. $`E`$ is a weighted $`\ell^1`$ space, and its dual is $`E^*`$ with the pairing $`\langle\xi,h\rangle`$.

**1.0. Preliminaries.**

(a) The coordinates are continuous on the compact set $`B`$ and separate its points. So on $`B`$ the topology of $`|\cdot|_{s'}`$ is the topology of coordinatewise convergence. Hence $`(\theta,z)\mapsto\theta\cdot z`$ is continuous from $`T^\infty\times B`$ to $`B`$, and a solution $`z:[0,T]\to B`$ of (1) is a continuous curve in $`h_{s'}`$.

(b) $`|I(z)-I(y)|_E\le|z-y|_{s'}(|z|_{s'}+|y|_{s'})`$, so $`K`$ is compact in $`E`$. In the same way $`g=(g_n)`$, $`g_n=2\mathrm{Re}(\bar z_nX_n)`$, is a continuous map from $`B`$ to $`E`$. Let $`C_g=\max_B|g|_E`$.

(c) For a solution of (1), $`I_n'=2\mathrm{Re}(\bar z_nz_n')=\varepsilon g_n(z)`$, hence
```math
I(z(t))-I(z(t'))=\varepsilon\int_{t'}^tg(z(r))\,dr\ \text{ in }E,\qquad|I(z(t))-I(z(t'))|_E\le\varepsilon C_g|t-t'|.\qquad(1.1)
```

(d) The ball $`\{|z|_s\le R\}`$, $`s>s'`$, is compact in $`h_{s'}`$, because $`\sum_{n>N}n^{2s'}|z_n|^2\le N^{-2(s-s')}R^2`$ on it and it is closed under coordinatewise convergence (Fatou).

**1.1. Slow time.** Suppose that the theorem is false. Then there are $`T_0,\delta>0`$, $`\varepsilon_j\to0`$ and solutions $`z^j:[0,T_j]\to B`$ of (1) with $`\varepsilon=\varepsilon_j`$, $`T_j\le T_0/\varepsilon_j`$ and $`|I(z^j(T_j))-I(z^j(0))|_E>\delta`$ (shorten the interval if necessary). Let $`a_j=\varepsilon_jT_j`$, $`J^j(\tau)=I(z^j(\tau/\varepsilon_j))`$ for $`0\le\tau\le a_j`$ and $`J^j(\tau)=J^j(a_j)`$ for $`a_j\le\tau\le T_0`$. By (1.1), $`C_g>0`$, $`\delta/C_g\le a_j\le T_0`$, and $`J^j:[0,T_0]\to K`$ is Lipschitz with constant $`C_g`$. By the Arzelà–Ascoli theorem, along a subsequence $`a_j\to a\in[\delta/C_g,T_0]`$ and $`J^j\to J`$ uniformly in the norm of $`E`$, where
```math
J:[0,T_0]\to K\ \text{is Lipschitz with constant }C_g,\qquad|J(a)-J(0)|_E\ge\delta.\qquad(1.2)
```
We shall show that $`J'=0`$ almost everywhere on $`(0,a)`$. This contradicts (1.2).

**1.2. $`J`$ is differentiable almost everywhere in the norm of $`E`$.** Each $`J_n`$ is Lipschitz. For almost all $`\tau`$ all derivatives $`h_n(\tau)=J_n'(\tau)`$ exist, and then $`\sum_{n\le N}w_n|h_n(\tau)|\le C_g`$ for all $`N`$ (pass to the limit in the difference quotients of the first $`N`$ coordinates). So $`\rho_N=\sum_{n>N}w_n|h_n|`$ is a bounded measurable function. Let $`\tau`$ be, in addition, a Lebesgue point of all $`\rho_N`$, $`N\ge1`$. Since $`J_n(\tau+r)-J_n(\tau)=\int_\tau^{\tau+r}h_n`$,
```math
\Big|\frac{J(\tau+r)-J(\tau)}r-h(\tau)\Big|_E\le\sum_{n\le N}w_n\Big|\frac{J_n(\tau+r)-J_n(\tau)}r-h_n(\tau)\Big|+\Big|\frac1r\int_\tau^{\tau+r}\rho_N\Big|+\rho_N(\tau).
```
The upper limit for $`r\to0`$ is at most $`2\rho_N(\tau)`$, and $`\rho_N(\tau)\to0`$ as $`N\to\infty`$.

**1.3. Lemma 1.1.** *Let $`J`$ be differentiable in the norm of $`E`$ at $`\tau_0\in(0,a)`$. Put $`h=J'(\tau_0)`$, $`I^\circ=J(\tau_0)`$, $`\omega^\circ=\omega(I^\circ)`$ and $`M=\{k\inℤ^{(\infty)}:k\cdot\omega^\circ=0\}`$. Then $`h`$ lies in the closure in $`E`$ of the real linear span of $`M`$.*

*Proof.* By the Hahn–Banach theorem it is enough to show: if $`\xi\in E^*`$ and $`\langle\xi,k\rangle=0`$ for all $`k\in M`$, then $`\langle\xi,h\rangle=0`$. Fix such a $`\xi`$. Put $`G(z)=\langle\xi,g(z)\rangle`$, a continuous function on $`B`$, and $`C_G=\max_B|G|`$.

(i) *The group $`𝒯`$.* Let $`𝒯`$ be the closure of $`\{[t\omega^\circ]:t\inℝ\}`$ in $`T^\infty`$, a compact group, with normalized Haar measure $`m`$. For $`k\inℤ^{(\infty)}`$ let $`\chi_k(\theta)=e^{ik\cdot\theta}`$. Then $`\chi_k=1`$ on $`𝒯`$ if and only if $`k\in M`$. For all $`\varphi\in C(T^\infty)`$
```math
\frac1L\int_0^L\varphi([t\omega^\circ])\,dt\ \longrightarrow\ \int_{𝒯}\varphi\,dm\qquad(L\to\infty).\qquad(1.3)
```
For $`\varphi=\chi_k`$, $`k\in M`$, both sides are 1. For $`k\notin M`$ the left side is $`O(1/L)`$, and the right side is 0, since $`\chi_k`$ is a non-trivial character of $`𝒯`$. The general case follows because the trigonometric polynomials are dense in $`C(T^\infty)`$ (Stone–Weierstrass). Moreover
```math
[r\xi]\in𝒯\qquad\text{for all }r\inℝ.\qquad(1.4)
```
Indeed, let $`\theta=[r\xi]`$. Then $`\chi_k(\theta)=1`$ for $`k\in M`$. So $`\int_{𝒯}\chi_k(\theta+\eta)\,dm(\eta)=\chi_k(\theta)\int_{𝒯}\chi_k\,dm=\int_{𝒯}\chi_k\,dm`$ for every $`k`$ (for $`k\notin M`$ both sides vanish). By density the translate of $`m`$ by $`\theta`$ equals $`m`$. Comparing supports, $`\theta+𝒯=𝒯`$, so $`\theta\in𝒯`$.

(ii) *The averages of $`G`$ vanish.* Let $`z\in B`$. For $`\theta\in𝒯`$ apply (H3) at the point $`\theta\cdot z\in B`$:
```math
F(([\xi]+\theta)\cdot z)-F(\theta\cdot z)=-\int_0^1G(([r\xi]+\theta)\cdot z)\,dr .
```
Integrate over $`\theta\in𝒯`$ with respect to $`m`$. By (1.4) and the invariance of $`m`$ the left side becomes 0, and the right side (Fubini; everything is continuous) becomes $`-\int_{𝒯}G(\theta\cdot z)\,dm(\theta)`$. Hence
```math
\int_{𝒯}G(\theta\cdot z)\,dm(\theta)=0\qquad(z\in B).\qquad(1.5)
```

(iii) *Uniformity.* Let $`\eta(L)=\sup_{z\in B}\big|\frac1L\int_0^LG(R^{\omega^\circ}_tz)\,dt\big|`$. Then $`\eta(L)\to0`$ as $`L\to\infty`$. Indeed, the functions $`\varphi_z(\theta)=G(\theta\cdot z)`$, $`z\in B`$, form a compact subset of $`C(T^\infty)`$, the image of $`B`$ under a continuous map. The functionals $`\varphi\mapsto\frac1L\int_0^L\varphi([t\omega^\circ])dt`$ have norm at most 1 on $`C(T^\infty)`$ and converge pointwise to $`\varphi\mapsto\int_{𝒯}\varphi\,dm`$ by (1.3). So they converge uniformly on compact sets, and by (1.5) the limit at $`\varphi_z`$ is 0.

(iv) *Comparison with the linear flow.* For all $`L,c>0`$ there are $`r_c>0`$ and $`j_c`$ such that for $`j\ge j_c`$, $`\tau\in[\tau_0,\tau_0+r_c]`$ and $`t\in[0,L]`$ we have $`\tau+\varepsilon_jt\le a_j`$ and
```math
\big|G(z^j(\tau/\varepsilon_j+t))-G(R^{\omega^\circ}_tz^j(\tau/\varepsilon_j))\big|\le c.\qquad(1.6)
```
The first property holds if $`\tau_0+r_c<a`$ and $`j_c`$ is large, since $`a_j\to a`$. Suppose (1.6) fails for every choice of $`r_c`$, $`j_c`$. Then, along a subsequence (again denoted by $`j`$), there are $`\tau_j\ge\tau_0`$, $`\tau_j\to\tau_0`$, and $`t_j\in[0,L]`$ that violate it for $`\tau=\tau_j`$, $`t=t_j`$. Let $`y^j(t)=z^j(\tau_j/\varepsilon_j+t)`$, $`0\le t\le L`$. After passing to a subsequence $`y^j(0)\to y`$ in $`B`$ and $`t_j\to t_\infty`$. Uniformly in $`t\in[0,L]`$
```math
|I(y^j(t))-I^\circ|_E=|J^j(\tau_j+\varepsilon_jt)-J(\tau_0)|_E\le\sup|J^j-J|_E+C_g(\tau_j-\tau_0+\varepsilon_jL)\to0 .
```
By (H1), $`\omega_n(I(y^j(t)))\to\omega_n^\circ`$ uniformly on $`[0,L]`$, for each fixed $`n`$. Therefore
```math
\frac d{dt}\big(e^{it\omega_n^\circ}y^j_n\big)=e^{it\omega_n^\circ}\Big(-i\big(\omega_n(I(y^j))-\omega_n^\circ\big)y^j_n+\varepsilon_jX_n(y^j)\Big)\to0
```
uniformly on $`[0,L]`$, and $`y^j_n(t)-e^{-it\omega_n^\circ}y^j_n(0)\to0`$ uniformly on $`[0,L]`$, for each $`n`$. So $`y^j(t_j)`$ and $`R^{\omega^\circ}_{t_j}y^j(0)`$ converge coordinatewise to the same point $`R^{\omega^\circ}_{t_\infty}y`$. By 1.0(a) they converge in $`B`$, and $`G`$ is continuous. So the left side of (1.6) at $`(\tau_j,t_j)`$ tends to 0, a contradiction.

(v) *Conclusion.* Fix $`L`$ and $`c`$, let $`0<r\le r_c`$, $`j\ge j_c`$, and put $`\Psi_j(\tau)=G(z^j(\tau/\varepsilon_j))`$. By (1.1), $`\langle\xi,J^j(\tau_0+r)-J^j(\tau_0)\rangle=\int_{\tau_0}^{\tau_0+r}\Psi_j(\tau)\,d\tau`$. For $`0\le t\le L`$ this differs from $`\int_{\tau_0}^{\tau_0+r}\Psi_j(\tau+\varepsilon_jt)\,d\tau`$ by at most $`2\varepsilon_jLC_G`$. Average over $`t\in[0,L]`$ and use (1.6) and (iii):
```math
\big|\langle\xi,J^j(\tau_0+r)-J^j(\tau_0)\rangle\big|\le2\varepsilon_jLC_G+\int_{\tau_0}^{\tau_0+r}\Big|\frac1L\int_0^LG(z^j(\tau/\varepsilon_j+t))\,dt\Big|d\tau\le2\varepsilon_jLC_G+r\,(c+\eta(L)).
```
Let first $`j\to\infty`$, then divide by $`r`$ and let $`r\to0`$. This gives $`|\langle\xi,h\rangle|\le c+\eta(L)`$. Now let $`c\to0`$ and then $`L\to\infty`$. ∎

**1.4. Resonances are kept at almost every point.** For $`k\inℤ^{(\infty)}`$ let $`\varphi_k(\tau)=k\cdot\omega(J(\tau))=\sum k_n\lambda_n+\langle\Omega(J(\tau)),k\rangle`$. By (H1), $`\varphi_k`$ is continuous, and where $`J`$ is differentiable in $`E`$, $`\varphi_k`$ is differentiable with $`\varphi_k'=\langle A(J)J',k\rangle`$. If $`\varphi_k`$ is differentiable at $`\tau_0`$ and $`\tau_0`$ is an accumulation point of zeros of $`\varphi_k`$, then $`\varphi_k'(\tau_0)=0`$. The isolated zeros of $`\varphi_k`$ form a countable set, and $`ℤ^{(\infty)}`$ is countable. Together with 1.2: for almost every $`\tau_0\in(0,a)`$, $`J`$ is differentiable at $`\tau_0`$ in the norm of $`E`$, and $`h=J'(\tau_0)`$ satisfies
```math
\langle A(J(\tau_0))h,k\rangle=0\quad\text{for all }k\inℤ^{(\infty)}\text{ with }k\cdot\omega(J(\tau_0))=0.\qquad(1.7)
```

**1.5. End of the proof.** Let $`\tau_0`$ be as in 1.4. The functional $`A(J(\tau_0))h\in E^*`$ is continuous on $`E`$ and vanishes on $`M`$ by (1.7), hence on the closed span of $`M`$, which contains $`h`$ by Lemma 1.1. So $`\langle A(J(\tau_0))h,h\rangle=0`$. If $`J_n(\tau_0)=0`$, the function $`J_n\ge0`$ has a minimum at $`\tau_0`$, so $`h_n=0`$. By (H2), or by (H2′), $`h=0`$. Thus $`J'=0`$ almost everywhere on $`(0,a)`$, the Lipschitz functions $`J_n`$ are constant on $`[0,a]`$, and $`J(a)=J(0)`$. This contradicts (1.2). ∎

A second proof of Theorem 1, by limit measures, is in Section 4 of the first audit report [A1].

## 2. The perturbed equations: solutions and Sobolev norms

**2.1. Notation.** Let $`\ell=1`$ for KdV and $`\ell=2\pi`$ for Benjamin–Ono (BO), $`𝕋_\ell=ℝ/\ellℤ`$, $`\partial=\partial_x`$,
```math
\langle a,b\rangle=\frac1\ell\int_0^\ell a\bar b\,dx,\quad\|a\|^2=\langle a,a\rangle,\quad\|a\|_{H^m}^2=\sum_{j\le m}\|\partial^ja\|^2 .
```
$`L^q`$ norms are taken with respect to $`dx/\ell`$. $`H^m_0`$ is the space of real functions in $`H^m(𝕋_\ell)`$ with mean value 0, and $`H_0^\infty=\bigcap_mH_0^m`$. Both equations have the form
```math
u_t=Pu+\partial\big(N_0(u)+\varepsilon f(x,u)\big),\qquad0\le\varepsilon\le1,\qquad(2.1)
```
KdV: $`P=-\partial^3`$, $`N_0(u)=3u^2`$. BO: $`P=ℋ\partial^2`$, $`ℋe^{inx}=-i\,\mathrm{sign}(n)e^{inx}`$, $`N_0(u)=-u^2`$. $`P`$ is a real skew-adjoint Fourier multiplier. $`\partial(f(x,u))`$ is the total derivative, so mean values are conserved. "Smooth" means $`C^\infty`$ in $`(t,x)`$. $`C`$ denotes constants that depend only on the quantities named.

**Lemma 2.1.** Let $`v,a,b\in C^\infty(𝕋_\ell;ℂ)`$ and $`r\ge1`$ an integer.
(a) $`\|\partial^jv\|_{L^{2r/j}}\le C_r\|v\|_\infty^{1-j/r}\|\partial^rv\|^{j/r}`$ for $`1\le j\le r`$.
(b) If $`0\le\beta_1,\dots,\beta_b\le r`$ are integers and $`\sum\beta_i\le2r`$, then $`\int\prod_i|\partial^{\beta_i}v|\,\frac{dx}\ell\le C(1+\|v\|_\infty)^b(1+\|\partial^rv\|^2)`$, $`C=C(r,b)`$.
(c) $`\|ab\|_{H^k}\le C_k(\|a\|_{H^k}\|b\|_\infty+\|a\|_\infty\|b\|_{H^k})`$, $`k\ge0`$.

*Proof.* (a) It is enough to treat real $`v`$, not constant. Let $`q_j=2r/j`$, $`N_j=\|\partial^jv\|_{L^{q_j}}`$, $`N_0=\|v\|_\infty`$. For $`1\le j\le r-1`$ we have $`q_j>2`$, and integration by parts and Hölder's inequality give
```math
N_j^{q_j}=-(q_j-1)\int\partial^{j-1}v\,\partial^{j+1}v\,|\partial^jv|^{q_j-2}\tfrac{dx}\ell\le(q_j-1)N_{j-1}N_{j+1}N_j^{q_j-2},
```
because $`\frac{j-1}{2r}+\frac{j+1}{2r}+\frac{q_j-2}{q_j}=1`$. All $`N_j`$ are positive. So $`N_j^2\le C_*N_{j-1}N_{j+1}`$, the numbers $`N_jC_*^{-j(r-j)/2}`$ are logarithmically convex in $`j`$, and (a) follows. (b) Factors with $`\beta_i=0`$ are bounded by $`\|v\|_\infty`$; so let all $`\beta_i\ge1`$. Hölder's inequality with the exponents $`2r/\beta_i`$ and (a) give the bound $`C\|v\|_\infty^{b-\Sigma/r}\|\partial^rv\|^{\Sigma/r}`$ with $`\Sigma=\sum\beta_i\le2r`$ and $`\Sigma\le br`$. (c) By Leibniz' rule it is enough to bound $`\|\partial^ja\,\partial^{k-j}b\|`$ for $`0<j<k`$. By Hölder's inequality and (a) with $`r=k`$ it is at most $`C(\|a\|_\infty\|\partial^kb\|)^{1-j/k}(\|\partial^ka\|\,\|b\|_\infty)^{j/k}`$. ∎

**Lemma 2.2.** Let $`f\in C^\infty(𝕋_\ell\timesℝ)`$, $`m\ge2`$, $`u\in C^\infty(𝕋_\ell)`$ real, $`\|u\|_\infty+\|u_x\|_\infty\le M`$. With $`C=C(m,M,f)`$:
(i) $`|\langle\partial^{m+1}[f(x,u)],\partial^mu\rangle|\le C(1+\|u\|_{H^m}^2)`$;
(ii) $`\|f(x,u)\|_{H^m}\le C(1+\|u\|_{H^m})`$.

*Proof.* $`\partial^j[f(x,u)]`$ is a sum of terms $`c\,(\partial_x^\alpha\partial_u^bf)(x,u)\prod_{i=1}^b\partial^{\alpha_i}u`$ with $`\alpha_i\ge1`$, $`\alpha+\sum\alpha_i=j`$.
(ii) For $`j\le m`$ the square of the $`L^2`$ norm of such a term is bounded by Lemma 2.1(b) with $`r=m`$, $`v=u`$: the $`2b`$ factors have orders at most $`m`$ and total order at most $`2m`$.
(i) Let $`j=m+1`$. The term $`f_u(x,u)\partial^{m+1}u`$ contributes $`-\frac12\int(\partial^mu)^2\,\partial[f_u(x,u)]\frac{dx}\ell`$, which is at most $`C\|\partial^mu\|^2`$ in absolute value. Terms with $`\alpha\ge1`$: all $`\alpha_i\le m`$, and together with $`\partial^mu`$ the total order is at most $`2m`$; use Lemma 2.1(b) with $`r=m`$, $`v=u`$. Terms with $`\alpha=0`$, $`b\ge2`$: then $`\alpha_i\le m`$ and $`\sum\alpha_i=m+1`$. Write everything in terms of $`v=u_x`$, $`\|v\|_\infty\le M`$: the orders are $`m-1`$ and $`\alpha_i-1\le m-1`$, with sum $`2m-b\le2(m-1)`$; use Lemma 2.1(b) with $`r=m-1`$. ∎

**Lemma 2.3.** For every $`u_0\in H_0^\infty`$ and $`0\le\varepsilon\le1`$ equation (2.1) has a unique maximal smooth solution $`u:[0,T_{\max})\to H_0^\infty`$, $`u(0)=u_0`$. If $`T_{\max}<\infty`$, then $`\|u(t)\|_{H^2}\to\infty`$ as $`t\to T_{\max}`$.

*Proof.* Let $`\Pi_N`$ be the projection to the frequencies $`|n|\le N`$, $`\tilde f=N_0+\varepsilon f`$, and let $`u^N`$ solve the ordinary differential equation $`u^N_t=Pu^N+\Pi_N\partial[\tilde f(x,u^N)]`$, $`u^N(0)=\Pi_Nu_0`$. Since $`P`$ is skew-adjoint, Lemma 2.2(i) gives for $`m\ge2`$
```math
\tfrac d{dt}\|\partial^mu^N\|^2=2\langle\partial^{m+1}[\tilde f(x,u^N)],\partial^mu^N\rangle\le C(m,\|u^N\|_{W^{1,\infty}})(1+\|u^N\|_{H^m}^2),
```
uniformly in $`\varepsilon\in[0,1]`$. For mean value 0, $`\|u^N\|_{W^{1,\infty}}\le C\|\partial^2u^N\|`$. So $`m=2`$ gives a bound of $`\|u^N\|_{H^2}`$ on an interval $`[0,T_1]`$, where $`T_1>0`$ depends only on $`\|u_0\|_{H^2}`$ and $`f`$, and then every $`\|u^N\|_{H^m}`$ is bounded on $`[0,T_1]`$ uniformly in $`N`$. By the equation $`u^N_t`$ is bounded in every $`H^m`$. By compactness a subsequence converges in $`C([0,T_1],H^m)`$ for all $`m`$ to a solution, which is smooth by the equation. If $`u,\tilde u`$ are two solutions, $`w=u-\tilde u`$ satisfies $`w_t=Pw+\partial(cw)`$ with a smooth $`c`$, so $`\frac d{dt}\|w\|^2=\langle c_xw,w\rangle`$, and $`w=0`$ by Gronwall's lemma. For the last statement, $`T_1`$ may be chosen as a non-increasing function of $`\|u_0\|_{H^2}`$. If $`\|u(t_k)\|_{H^2}`$ were bounded for some $`t_k\to T_{\max}<\infty`$, the solution could be continued beyond $`T_{\max}`$ from a time $`t_k`$. ∎

**2.2. Energies.** Let $`m\ge3`$. An *energy of order* $`m`$ is a function $`ℰ:H_0^\infty\toℝ`$ that is differentiable along smooth curves, with $`\frac d{dt}ℰ(u(t))=dℰ(u(t))[u_t(t)]`$, $`dℰ(u)[v]`$ linear in $`v\in H_0^\infty`$, such that
(P1) $`dℰ(u)[Pu+\partial N_0(u)]=0`$ for all $`u\in H_0^\infty`$;
(P2) for $`f\in C^\infty`$, $`M>0`$ there is $`C`$ with $`|dℰ(u)[\partial(f(x,u))]|\le C(1+\|u\|_{H^m}^2)`$ if $`\|u\|_{H^2}\le M`$;
(P3) for $`M>0`$ there is $`C`$ with $`C^{-1}\|u\|_{H^m}^2-C\leℰ(u)\le C(1+\|u\|_{H^m}^2)`$ if $`\|u\|_{H^2}\le M`$.

**Lemma 2.4.** Suppose that there is an energy of order $`m`$. For all $`R,M,T_0,f`$ there is $`R'=R'(m,R,M,T_0,f)`$ such that every smooth solution of (2.1), $`0<\varepsilon\le1`$, on $`[0,T]`$, $`T\le T_0/\varepsilon`$, with $`\|u(0)\|_{H^m}\le R`$ and $`\|u(t)\|_{H^2}\le M`$ for $`0\le t\le T`$, satisfies $`\|u(t)\|_{H^m}\le R'`$ for $`0\le t\le T`$.

*Proof.* By (P1), (P2), (P3), $`\frac d{dt}ℰ(u)=\varepsilon\,dℰ(u)[\partial(f(x,u))]\le\varepsilon C_1(1+y)`$ with $`y=ℰ(u)+C\ge C^{-1}\|u\|_{H^m}^2`$. So $`1+y(t)\le(1+y(0))e^{C_1\varepsilon t}\le(1+y(0))e^{C_1T_0}`$. ∎

**Proposition 2.5.** For KdV there is an energy of every order $`m\ge3`$.

*Proof.* We use the conservation laws of Miura, Gardner and Kruskal. For smooth $`v`$ and a number $`\eta`$, with $`u=v+\eta v_x+\eta^2v^2`$,
```math
u_t+u_{xxx}-6uu_x=(1+\eta\partial+2\eta^2v)\big(v_t+v_{xxx}-6vv_x-6\eta^2v^2v_x\big)\qquad(2.2)
```
(direct computation). For given $`u`$ define the formal power series $`v=\sum_{j\ge0}\eta^jv_j`$ by $`v+\eta v_x+\eta^2v^2=u`$:
```math
v_0=u,\quad v_1=-\partial u,\quad v_j=-\partial v_{j-1}-\sum_{i+k=j-2}v_iv_k\quad(j\ge2).
```
If $`u`$ solves KdV, (2.2) holds for formal power series, and $`1+\eta\partial+2\eta^2v`$ is injective on them. So $`v_t=\partial(-v_{xx}+3v^2+2\eta^2v^3)`$, and all $`\int v_j`$ are conserved. Give $`u`$ the weight 2 and $`\partial`$ the weight 1. Then $`v_j`$ is a polynomial in $`u,\partial u,\dots`$, homogeneous of weight $`j+2`$, with linear part $`(-1)^j\partial^ju`$. From $`\int v=\int u-\eta^2\int v^2`$ we get $`\int v_{2m+2}=-\sum_{i+k=2m}\int v_iv_k`$. Its quadratic part is $`-\sum_{i=0}^{2m}\int\partial^iu\,\partial^{2m-i}u=-\sum_{i=0}^{2m}(-1)^{m-i}\int(\partial^mu)^2=(-1)^{m+1}\int(\partial^mu)^2`$. Put
```math
ℰ(u)=(-1)^{m+1}\int_0^1v_{2m+2}\,dx=\int_0^1(\partial^mu)^2dx+\int_0^1Q_m\,dx,
```
where $`Q_m`$ is a linear combination of monomials $`\prod_{i=1}^d\partial^{\alpha_i}u`$, $`d\ge3`$, $`\sum\alpha_i=2m+4-2d\le2m-2`$. After integrations by parts we may assume that all $`\alpha_i\le m-1`$: if, say, $`\alpha_1=m+q`$, $`q\ge0`$, the other orders have sum at most $`m-2-q`$; move $`q+1`$ derivatives from the first factor to the others, whose orders are then at most $`m-1`$.
(P1) follows from the conservation of $`ℰ`$ along the smooth solution of KdV with initial value $`u`$ (Lemma 2.3 with $`\varepsilon=0`$).
(P3) By Lemma 2.1(b) with $`r=m-1`$, $`v=u`$, $`|\int Q_m|\le C(M)(1+\|\partial^{m-1}u\|^2)\le\frac12\|\partial^mu\|^2+C'(M)`$.
(P2) $`dℰ(u)[\partial(f(x,u))]=2\langle\partial^{m+1}[f(x,u)],\partial^mu\rangle+\int dQ_m(u)[\partial(f(x,u))]`$. The first term is treated by Lemma 2.2(i). The second one is a sum of integrals of $`\partial^{\alpha_i+1}[f(x,u)]\prod_{l\ne i}\partial^{\alpha_l}u`$. After expanding the first factor, all orders are at most $`m`$ and the total order is at most $`2m-1`$. Use Lemma 2.1(b) with $`r=m`$, $`v=u`$. ∎

**Proposition 2.6.** For BO there is an energy of every order $`m\ge3`$.

*Proof.* Let $`L^2_+`$ be the space of $`a\in L^2(𝕋_{2\pi};ℂ)`$ with $`\hat a(n)=0`$ for $`n<0`$, $`\Pi:L^2\to L^2_+`$ the orthogonal projection, $`D=-i\partial`$, $`T_ah=\Pi(ah)`$, and $`L_u=D-T_u`$ the Lax operator. All these operators preserve smoothness. For $`u\in H_0^\infty`$ put
```math
ℰ(u)=\|L_u^m\Pi u\|^2 .
```
This is a polynomial expression in $`u`$, so it is differentiable along smooth curves.

*(P1).* Since $`u`$ has mean value 0, $`L_u1=-\Pi u`$, so $`ℰ(u)=\|L_u^{m+1}1\|^2=\sum_{n\ge0}\lambda_n^{2m+2}|\langle1,f_n\rangle|^2`$, where $`\lambda_0<\lambda_1<\dots`$ are the eigenvalues of $`L_u`$ and $`f_n`$ the normalized eigenfunctions. By Gérard–Kappeler [GK, (3.13) and Corollary 3.1], $`\lambda_n=n-\sum_{k>n}\gamma_k`$ and $`|\langle1,f_n\rangle|^2`$ are functions of the numbers $`\gamma_k(u)`$, $`k\ge1`$, only. By [GK, Proposition 8.1, (8.5)], $`\gamma_k=|\zeta_k|^2`$ is constant along the solutions of BO. For smooth data these are the smooth solutions of Lemma 2.3 with $`\varepsilon=0`$: the solutions in [GK] are those of Molinet [GK, Remark 1.2(i)], and for a given initial value Molinet's solution is the only one that is a limit of smooth solutions in $`C([0,T];L^2)`$ [Mol, Remark 1.1]; a smooth solution is such a limit. (An algebraic proof of (P1), without any solution, is in Section 4.1 of the second audit report [A2].) So $`ℰ`$ is conserved along the smooth solutions of BO, and (P1) follows as before.

*Orders.* Let $`\|u\|_{H^2}\le M`$, $`A=1+\|u\|_{H^m}`$, $`v=\partial(f(x,u))`$. For a function $`a`$ and a real number $`\sigma`$ write $`\|a\|_{H^k}\preceq\sigma`$ if $`\|a\|_{H^k}\le CA^{\max(\sigma,0)/(m-2)}`$ with $`C=C(m,M,f)`$. We use $`\|b\|_\infty\le C\|b\|_{H^1}`$, Lemma 2.1(c), and the elementary fact
```math
\max(x,0)+\max(y,0)\le\max(z,0)\quad\text{if }x\le z,\ y\le z,\ x+y\le z.\qquad(2.3)
```

(a) $`\|u\|_{H^k}\preceq k-2`$ for $`0\le k\le m`$, by interpolation between $`H^2`$ and $`H^m`$.

(b) $`w_j:=L_u^j\Pi u`$ satisfies $`\|w_j\|_{H^k}\preceq j+k-2`$ for $`j,k\ge0`$, $`j+k\le m`$. Induction on $`j`$; $`j=0`$ is (a). $`w_{j+1}=Dw_j-\Pi(uw_j)`$. The first term is $`\preceq j+k-1`$ in $`H^k`$. For the second one, $`\|uw_j\|_{H^k}\le C(\|u\|_{H^k}\|w_j\|_{H^1}+\|u\|_{H^1}\|w_j\|_{H^k})`$, and (2.3) with $`x=k-2`$, $`y=j-1`$, $`z=j+k-1`$ applies.

(c) $`\|v\|_{H^k}\preceq k-1`$ for $`0\le k\le m-1`$: for $`k\ge1`$ by Lemma 2.2(ii) (with $`k+1`$ in place of $`m`$) and (a); for $`k=0`$ use $`\|v\|\le\|v\|_{H^1}\le C`$.

(d) $`y_j:=L_u^j\Pi v`$ satisfies $`\|y_j\|_{H^k}\preceq j+k-1`$ for $`j+k\le m-1`$. Induction as in (b), with (2.3) for $`x=k-2`$, $`y=j`$, $`z=j+k`$.

(e) Let $`0\le i\le m-1`$, $`\varrho=m-2-i\ge-1`$, $`h_i:=T_vw_{m-1-i}`$. Then $`\|L_u^jh_i\|_{H^k}\preceq j+k+\varrho`$ for $`j+k\le i`$. For $`j=0`$: $`\|vw_{m-1-i}\|_{H^k}\le C(\|v\|_{H^k}\|w_{m-1-i}\|_{H^1}+\|v\|_{H^1}\|w_{m-1-i}\|_{H^k})`$; by (b), (c) the first product has the exponents $`x=k-1`$, $`y=\varrho`$, and (2.3) applies with $`z=k+\varrho`$; in the second one $`\|v\|_{H^1}\le C`$, and the other factor has the exponent $`\varrho+k-1`$. Induction step: $`DL_u^jh_i`$ is clear, and for $`uL_u^jh_i`$ use (2.3) with $`x=k-2`$, $`y=j+1+\varrho`$, $`z=j+k+1+\varrho`$ (here $`x+y\le z`$ and $`x\le z`$, since $`\varrho\ge-1`$). For $`j=i`$, $`k=0`$:
```math
\|L_u^iT_vw_{m-1-i}\|\le CA\qquad(0\le i\le m-1).\qquad(2.4)
```

(f) $`L_u^m=D^m-\sum_{i=0}^{m-1}D^iT_uL_u^{m-1-i}`$. Hence $`r:=w_m-D^m\Pi u=-\sum_iD^iT_uw_{m-1-i}`$, and
```math
\|r\|_{H^1}\le CA,\qquad\|r\|\le CA^{(m-3)/(m-2)}.\qquad(2.5)
```
Indeed $`\|D^iT_uw_{m-1-i}\|_{H^1}\le\|uw_{m-1-i}\|_{H^{i+1}}\le C(\|u\|_{H^{i+1}}\|w_{m-1-i}\|_{H^1}+\|u\|_{H^1}\|w_{m-1-i}\|_{H^{i+1}})`$, with exponents $`(i-1)`$, $`(m-2-i)`$ for the first product and $`m-2`$ for the second; use (2.3) with $`z=m-2`$. For the $`L^2`$ norm and $`i\ge1`$ take $`H^i`$ instead of $`H^{i+1}`$: exponents $`(i-2)`$, $`(m-2-i)`$ and $`m-3`$; use (2.3) with $`z=m-3`$. For $`i=0`$, $`\|uw_{m-1}\|\le\|u\|_\infty\|w_{m-1}\|\preceq m-3`$.

(g) In the same way $`L_u^m\Pi v-D^m\Pi v=-\sum_iD^iT_uy_{m-1-i}`$ has $`L^2`$ norm at most $`CA`$: for $`i\ge1`$, $`\|uy_{m-1-i}\|_{H^i}`$ has the exponents $`(i-2)`$, $`(m-1-i)`$ and $`m-2`$ by (a), (d); use (2.3) with $`z=m-2`$. For $`i=0`$, $`\|uy_{m-1}\|\le C\|y_{m-1}\|\preceq m-2`$.

*(P3).* $`\|D^m\Pi u\|^2=\frac12\|\partial^mu\|^2`$ for real $`u`$ with mean value 0. By (2.5) $`\big|ℰ(u)^{1/2}-\|D^m\Pi u\|\big|\le CA^{(m-3)/(m-2)}`$, and the exponent is smaller than 1.

*(P2).* Since $`L_{u+\tau v}=L_u-\tau T_v`$,
```math
dℰ(u)[v]=2\,\mathrm{Re}\Big\langle L_u^m\Pi v-\sum_{i=0}^{m-1}L_u^iT_vw_{m-1-i},\,w_m\Big\rangle .
```
By (b) $`\|w_m\|\le CA`$. By (2.4) and (g), up to an error $`\le CA^2`$ this is
```math
2\,\mathrm{Re}\langle D^m\Pi v,w_m\rangle=2\,\mathrm{Re}\langle D^m\Pi v,D^m\Pi u\rangle+2\,\mathrm{Re}\langle D^{m-1}\Pi v,Dr\rangle .
```
The last term is at most $`2\|v\|_{H^{m-1}}\|r\|_{H^1}\le CA^2`$ by (c) and (2.5). For real functions $`a,b`$ with mean value 0, $`2\,\mathrm{Re}\langle\Pi a,\Pi b\rangle=\langle a,b\rangle`$. So the first term is $`\langle\partial^mv,\partial^mu\rangle=\langle\partial^{m+1}[f(x,u)],\partial^mu\rangle`$, which is at most $`CA^2`$ by Lemma 2.2(i). ∎

A second proof of Proposition 2.6, from the Lax pair and one count of frequencies, is in Section 4 of the second audit report [A2].

## 3. Passage to system (1). Proof of Theorems 2 and 3

**3.1. Quoted facts on the Birkhoff maps.**

*KdV* [KMMT, Theorem 2.2]. There is a map $`q\mapsto(z_n(q))_{n\inℤ}`$, $`z_0=0`$, analytic on a complex neighbourhood of $`H_0^{-1}`$, with $`z_{-n}=\overline{z_n}`$ for real $`q`$, such that with the bracket $`\{F,G\}=\int_0^1\nabla F\,\partial_x\nabla G\,dx`$ one has $`\{z_n,z_{-n}\}=i`$ for $`n\ge1`$ and all other brackets between coordinates vanish. For every $`s\ge-1`$ its restriction to $`H_0^s`$ is a bianalytic diffeomorphism onto the space of sequences $`(z_n)`$, $`z_{-n}=\overline{z_n}`$, with $`\sum|n|^{2s+1}|z_n|^2<\infty`$. The actions are $`I_n=z_nz_{-n}=|z_n|^2`$, given by the contour integral [KMMT, (2.6)]. The Hamiltonian $`H^{kdv}(u)=\int_0^1(\frac12u_x^2+u^3)dx`$ is a function $`H`$ of the actions, and KdV becomes [KMMT, Introduction] $`\dot z_{n}=i\omega_nz_n`$, $`\dot z_{-n}=-i\omega_nz_{-n}`$ with $`\omega_n=\partial H/\partial I_n`$. We put $`\Phi_n(u)=z_{-n}(u)`$, $`n\ge1`$.

*BO* [GK, Theorem 1, Proposition 5.1, Corollary 7.1, Proposition 8.1], [GKT, Theorem 1.1]. There are functions $`\zeta_n:L^2_{r,0}=H_0^0\toℂ`$, $`n\ge1`$, real analytic, with gradients $`\nabla\zeta_n:H_0^0\to H^1`$ real analytic. With $`\{F,G\}=\frac1{2\pi}\int_0^{2\pi}(\partial_x\nabla F)\nabla G\,dx`$ one has $`\{\zeta_n,\overline{\zeta_k}\}=-i\delta_{nk}`$, $`\{\zeta_n,\zeta_k\}=0`$ on $`H_0^0`$. For every $`s>-\frac12`$ the map $`u\mapsto(\zeta_n(u))_{n\ge1}`$ is a real analytic diffeomorphism from $`H_0^s`$ onto $`h_{s+1/2}`$ (real Hilbert spaces). Along the solutions of BO, $`\zeta_n(u(t))=\zeta_n(u_0)e^{i\omega_nt}`$, $`\omega_n=n^2-2\sum_k\min(k,n)\gamma_k`$, $`\gamma_k=|\zeta_k|^2`$. We put $`\Phi_n(u)=\overline{\zeta_n(u)}`$.

In both cases let $`\Phi=(\Phi_n)_{n\ge1}`$, $`I_n(u)=|\Phi_n(u)|^2`$, and let $`\nabla`$ be the gradient with respect to the bilinear form, $`dF(u)[v]=\frac1\ell\int_0^\ell\nabla F(u)\,v\,dx`$, also for complex valued $`F`$. Then:

(Φ1) For every integer $`m\ge0`$, $`\Phi`$ is a $`C^1`$ diffeomorphism from $`H_0^m`$ onto $`h_{m+1/2}`$.

(Φ2) $`I_n`$ is $`C^1`$ on $`H_0^0`$, $`\nabla I_n(u)\in H^1`$ depends continuously on $`u\in H_0^0`$, and $`d\Phi_k(u)[\partial_x\nabla I_n(u)]=-i\delta_{kn}\Phi_n(u)`$.

(Φ3) $`d\Phi_n(u)[Pu+\partial_xN_0(u)]=-i\omega_n(I(u))\Phi_n(u)`$ for $`u\in H_0^\infty`$.

(Φ1) is quoted. (Φ3) follows by differentiating the solution with initial value $`u`$ at $`t=0`$ (for BO and smooth data see (P1) in the proof of Proposition 2.6). (Φ2), KdV: $`I_n`$ is analytic on $`H_0^{-1}`$, so $`\nabla I_n:H_0^{-1}\to H_0^1`$ is continuous, and $`d\Phi_k[\partial_x\nabla I_n]=\{z_{-k},z_nz_{-n}\}=z_{-n}\{z_{-k},z_n\}=-i\delta_{kn}z_{-n}`$. BO: $`d\zeta_k[\partial_x\nabla I_n]=\frac1{2\pi}\int\nabla\zeta_k\,\partial_x\nabla I_n=-\{\zeta_k,\zeta_n\overline{\zeta_n}\}=i\delta_{kn}\zeta_n`$; take complex conjugates.

**3.2. Lemma 3.1.** *Let $`B\subset h_{5/2}`$ be compact in $`h_{5/2}`$ and invariant under all rotations. For $`z\in B`$ let $`u=\Phi^{-1}(z)\in H_0^2`$ and*
```math
X_n(z)=d\Phi_n(u)[\partial_x(f(x,u))],\qquad F(z)=\frac1\ell\int_0^\ell𝔣(x,u(x))\,dx,\quad𝔣(x,y)=\int_0^yf(x,y')dy'.
```
*Then $`B`$ is compact in $`h_{s'}`$ and (H3) holds, for $`s'=\frac32`$ and for $`s'=\frac12`$. If $`u`$ is a smooth solution of (2.1) on $`[0,T]`$ and $`\Phi(u(t))\in B`$ for all $`t`$, then $`z(t)=\Phi(u(t))`$ is a solution of (1) with $`\omega_n`$ from (Φ3).*

*Proof.* On $`B`$ the topologies of $`h_{5/2}`$, $`h_{3/2}`$, $`h_{1/2}`$ coincide (as in 1.0(a)). $`u=\Phi^{-1}(z)\in H_0^2`$ depends continuously on $`z\in B`$, so $`\partial_x(f(x,u))\in H_0^1`$ does, and $`d\Phi(u):H_0^1\to h_{3/2}`$ depends continuously on $`u`$. So $`X:B\to h_{3/2}`$ is continuous, and $`F`$ is continuous. As $`I_n=|\Phi_n|^2`$,
```math
g_n(z)=2\,\mathrm{Re}(\bar z_nX_n(z))=dI_n(u)[\partial_x(f(x,u))].
```
Let $`\xi`$ have finite support, $`z\in B`$, $`z(r)=R^\xi_rz`$, $`u(r)=\Phi^{-1}(z(r))`$. By (Φ1) with $`m=2`$, $`u(r)`$ is a $`C^1`$ curve in $`H_0^2`$ and $`d\Phi(u)[u'(r)]=z'(r)=(-i\xi_kz_k(r))_k`$. By (Φ2) the vector $`\sum_n\xi_n\partial_x\nabla I_n(u(r))\in H_0^0`$ has the same image under $`d\Phi(u(r))`$, which is injective on $`H_0^0`$ by (Φ1) with $`m=0`$. Hence $`u'(r)=\sum_n\xi_n\partial_x\nabla I_n(u(r))`$ and
```math
\frac d{dr}F(z(r))=\langle f(x,u),u'\rangle=-\sum_n\xi_n\langle\partial_x(f(x,u)),\nabla I_n(u)\rangle=-\sum_n\xi_ng_n(z(r)).
```
Integration over $`[0,1]`$ gives the formula in (H3) for $`\xi`$ of finite support. Let now $`\xi\in E^*`$, $`\xi^N=(\xi_n1_{n\le N})`$. For every $`r\in[0,1]`$, $`R^{\xi^N}_rz\to R^\xi_rz`$ in $`B`$ (coordinatewise, so in the norm). Since $`F`$ and $`g:B\to E`$ are continuous, $`F(R^{\xi^N}_1z)\to F(R^\xi_1z)`$ and $`\langle\xi^N,g(R^{\xi^N}_rz)\rangle\to\langle\xi,g(R^\xi_rz)\rangle`$, with the common bound $`|\xi|_{E^*}\max_B|g|_E`$. By dominated convergence (H3) holds for $`\xi`$.
Finally, for a smooth solution, (Φ3) and the definition of $`X`$ give $`z_n'=d\Phi_n(u)[u_t]=-i\omega_n(I(z))z_n+\varepsilon X_n(z)`$, and $`z_n\in C^1`$. ∎

**3.3. (H1) and (H2).**

*KdV*, $`s'=\frac32`$, $`E=E_3`$. By Lemma 4.1 below, applied to $`H^{kdv}\circ\Phi^{-1}`$ on $`h_{3/2}`$, $`H`$ is real analytic on an open neighbourhood of $`E_3^+`$ in $`E_3`$. (H1) holds with $`\lambda_n=0`$, $`\Omega=dH`$, $`A=d^2H`$, for every compact $`K\subset E_3^+`$. (H2) is Theorem 4.

*BO*, $`s'=\frac12`$, $`E=E_1`$. $`\lambda_n=n^2`$, $`\Omega_n(I)=-2\sum_k\min(n,k)I_k`$. This is a bounded linear map $`E_1\to E_1^*`$, since $`|\Omega_n(I)|\le2n\sum_k|I_k|`$. For $`h\in E_1`$
```math
\langle A h,h\rangle=-2\sum_{n,k}\min(n,k)h_nh_k=-2\sum_{j\ge1}\Big(\sum_{k\ge j}h_k\Big)^2,\qquad(3.1)
```
which is negative for $`h\ne0`$, because $`h_j`$ is the difference of two consecutive tails. So (H1), (H2) hold.

**3.4. End of the proof of Theorems 2 and 3.** Let $`s'=\frac32`$ for KdV, $`s'=\frac12`$ for BO. Fix $`p\ge3`$, $`f`$, $`R`$, $`T_0`$, $`\delta`$.

*Constants.* For $`\varrho>0`$ let $`ℬ_\varrho=\{u\in H_0^p:\|u\|_{H^p}\le\varrho\}`$. This set is compact in $`H_0^{p-1}`$. So $`\Phi(ℬ_\varrho)`$ is compact in $`h_{p-1/2}`$, and so is $`T^\infty\cdot\Phi(ℬ_\varrho)`$, because the action $`T^\infty\times h_{p-1/2}\to h_{p-1/2}`$ is continuous (dominated convergence). Let $`𝒞=T^\infty\cdot\Phi(ℬ_R)`$. There are $`M\ge1`$ and $`\delta_0\in(0,1]`$ such that
```math
y\in h_{5/2},\ \mathrm{dist}_{h_{5/2}}(y,𝒞)\le\delta_0\ \Longrightarrow\ \|\Phi^{-1}(y)\|_{H^2}\le M.\qquad(3.2)
```
Otherwise there would be $`y_j`$ with $`\mathrm{dist}(y_j,𝒞)\to0`$ and $`\|\Phi^{-1}(y_j)\|_{H^2}\to\infty`$; as $`𝒞`$ is compact in $`h_{5/2}`$ ($`p-\frac12\ge\frac52`$), a subsequence converges to a point of $`𝒞`$, and $`\Phi^{-1}:h_{5/2}\to H_0^2`$ is continuous, a contradiction. Let $`R'\ge R`$ be a constant as in Lemma 2.4 for $`m=p`$, the radius $`R`$, the time $`T_0`$ and $`M+1`$ in place of $`M`$ (Propositions 2.5, 2.6). Put
```math
B=T^\infty\cdot\Phi(ℬ_{R'}),\qquad K=I(B).
```
$`B`$ is compact in $`h_{p-1/2}`$ and rotation invariant. $`K`$ is compact in $`E_{2p-1}`$ (as in 1.0(b)), and $`E_{2p-1}\subset E=E_{2s'}`$. So on $`K`$ the two norms define the same topology, and by compactness there is $`\delta_1>0`$ with
```math
I,I'\in K,\ |I-I'|_E\le\delta_1\ \Longrightarrow\ |I-I'|_{E_{2p-1}}\le\min(\delta,\delta_0^2).\qquad(3.3)
```
By 3.2 and 3.3 the hypotheses of Theorem 1 hold for $`B`$. Let $`\varepsilon_0\in(0,1]`$ be the number that Theorem 1 gives for $`T_0`$ and $`\delta_1`$.

*Continuity argument.* Let $`0<\varepsilon\le\varepsilon_0`$, $`u_0\in H_0^\infty`$, $`\|u_0\|_{H^p}\le R`$, and let $`u`$ be the maximal smooth solution on $`[0,T_{\max})`$. Let $`T^\sharp`$ be the supremum of all $`T<T_{\max}`$, $`T\le T_0/\varepsilon`$, such that $`\|u(t)\|_{H^2}\le M+1`$ on $`[0,T]`$. By (3.2), $`\|u_0\|_{H^2}\le M`$, so $`T^\sharp>0`$. For $`T<T^\sharp`$ Lemma 2.4 gives $`u(t)\inℬ_{R'}`$ on $`[0,T]`$. So $`z(t)=\Phi(u(t))\in B`$ is a solution of (1) by Lemma 3.1, and Theorem 1 and (3.3) give
```math
\sum_nn^{2p-1}|I_n(u(t))-I_n(u_0)|\le\min(\delta,\delta_0^2)\qquad(0\le t< T^\sharp).\qquad(3.4)
```
For such $`t`$ choose $`\theta\in T^\infty`$ such that $`\theta_n`$ rotates $`z_n(0)`$ to the argument of $`z_n(t)`$ ($`\theta_n`$ is arbitrary if one of the two numbers is 0). Then $`|z_n(t)-(\theta\cdot z(0))_n|^2=(|z_n(t)|-|z_n(0)|)^2\le|I_n(u(t))-I_n(u_0)|`$. Since $`5\le2p-1`$, $`|z(t)-\theta\cdot z(0)|_{5/2}^2\le\delta_0^2`$. As $`\theta\cdot z(0)\in𝒞`$, (3.2) gives $`\|u(t)\|_{H^2}\le M`$ for $`0\le t<T^\sharp`$.
If $`T_{\max}\le T_0/\varepsilon`$, then $`T^\sharp<T_{\max}`$ by Lemma 2.3, and by continuity $`\|u\|_{H^2}\le M+1`$ on a longer interval, which contradicts the definition of $`T^\sharp`$. So $`T_{\max}>T_0/\varepsilon`$, and in the same way $`T^\sharp=T_0/\varepsilon`$. By continuity (3.4) and $`\|u(t)\|_{H^p}\le R'`$ hold on $`[0,T_0/\varepsilon]`$. ∎

**Remark 3.2.** The proof also gives: $`u(t)`$ stays, up to the time $`T_0/\varepsilon`$, in a small neighbourhood in $`H^{p-1}`$ of the isospectral torus $`\{\Phi^{-1}(\theta\cdot\Phi(u_0)):\theta\in T^\infty\}`$ of its initial value: for every $`\kappa>0`$ there is $`\varepsilon_0(\kappa)>0`$ (depending also on $`p,f,R,T_0`$) such that for $`0<\varepsilon\le\varepsilon_0(\kappa)`$ the distance in $`H^{p-1}`$ is at most $`\kappa`$, since $`\Phi^{-1}`$ is uniformly continuous on $`B\subset h_{p-1/2}`$.

**Remark 3.3 (larger weights).** In Theorems 2 and 3 the weight $`n^{2p-1}`$ may be replaced by $`n^\beta`$ with any $`\beta<2p+1`$; $`\varepsilon_0`$ then depends on $`\beta`$ too. We may assume $`\beta\ge2p-1`$. Put $`\sigma=\frac{\beta-1}2\in[p-1,p)`$ and replace $`H_0^{p-1}`$, $`h_{p-1/2}`$, $`E_{2p-1}`$ in 3.4 by $`H_0^\sigma`$, $`h_{\sigma+1/2}`$, $`E_{2\sigma+1}`$. The balls $`ℬ_\varrho`$ are compact in $`H_0^\sigma`$, and the quoted theorems contain that $`\Phi:H_0^\sigma\to h_{\sigma+1/2}`$ is a homeomorphism for every real $`\sigma\ge0`$ ([KMMT, Theorem 2.2(ii)] for real $`s\ge-1`$, [GKT, Theorem 1.1] for real $`s>-\frac12`$). Nothing else changes.

*Section 4, the strict concavity of the KdV Hamiltonian (proof of Theorem 4), is in [`INDEPENDENT-PROOF-PART-10B-2.md`](INDEPENDENT-PROOF-PART-10B-2.md).*

## 5. What this does and does not settle

**Settled.**

1. Claim A is true as stated. It holds for every rotation invariant compact set $`B\subset h_{s'}`$, not only for balls of $`h_s`$, and (H2) may be weakened to (H2′).
2. Claim B is true as stated, for every integer $`p\ge3`$. (SC) need not be assumed; it is Theorem 4.
3. Claim C is true for every integer $`p\ge3`$.
4. In B and C the change of the actions is small in the stronger norm $`\sum n^{2p-1}|\cdot|`$ (even with any weight $`n^\beta`$, $`\beta<2p+1`$, Remark 3.3), the $`H^p`$ norm stays bounded, and the solution stays close to the isospectral torus of its initial value in $`H^{p-1}`$ (Remark 3.2). The time may be $`T_*(\varepsilon)/\varepsilon`$ with some $`T_*(\varepsilon)\to\infty`$ (Corollary 5).
5. For perturbations $`\varepsilon\,\partial_x\big(f(x,u)\big)`$ and times $`T_0/\varepsilon`$ (any $`T_0`$) this is a positive answer to Problem 4.18 of Huang–Kuksin [HK]: "Is it possible to prove a long-time stability result for perturbed KdV under hamiltonian perturbations, e.g. for equation (4.1), that holds for all 'smooth' initial data?" (This is the case $`p=1`$ in the terminology of [HK, Section 4.6], where times of order $`\varepsilon^{-p}`$, $`p\ge1`$, are considered; the perturbation is that of the Example in [HK, Section 4.1], where $`f`$ is analytic in $`u`$.)

**Not settled.**

1. The proof is by compactness. It gives no rate for $`\delta_*(\varepsilon)`$, $`T_*(\varepsilon)`$ and no computable $`\varepsilon_0`$. Times of the order of a power $`\varepsilon^{-1-a}`$, or exponential times as in Nekhoroshev's theorem, are not reached for general data.
2. The actions are controlled in a weaker norm than the one that bounds the data. Nothing is said about $`\sum n^{2p+1}|I_n(t)-I_n(0)|`$ for data bounded in $`H^p`$.
3. Data are smooth and bounded in $`H^p`$, $`p\ge3`$ an integer. Lower regularity is not considered. In Theorem 1 the solution must stay in $`B`$; this is a hypothesis there, and it is proved for the two equations.
4. Theorem 4 treats directions $`h`$ with $`h_n=0`$ where $`I_n=0`$, which is what (H2) needs. It is a strict inequality for each $`(I,h)`$, for actions of $`H^1`$ potentials only, not for all $`I\in\ell^2_+`$. It gives no lower bound $`-d^2H(I)[h,h]\ge c\sum h_n^2`$ with $`c>0`$, not even for one fixed $`I`$ with infinitely many open gaps. Such a bound, for all $`I\in\ell^2_+`$ and all $`h\in\ell^2`$, is Theorem 18 of Part 10A (see Section 6).
5. Nothing is said about perturbations that are not Hamiltonian. (H3) is used in an essential way, and by the remark in Section 0 some condition of the type (H2′) is needed.

## 6. What is new and what is due to others

*Due to others.* Birkhoff coordinates and their mapping properties: Kappeler, Pöschel, Möhr, Topalov for KdV, Gérard, Kappeler, Topalov for BO. The formula for the BO frequencies, from which (3.1) is read off: Gérard–Kappeler. The quadratic form in (3.1) was used for long-time stability before by Bambusi–Gérard [BG, (2.6) and Section 3.1]. Concavity (not strict) of the KdV Hamiltonian on all actions, and the conjecture of strictness: Korotyaev–Kuksin [KK, Corollary 1.2, Remark 5]. Strict concavity on $`\ell^2_+`$ with a bound $`-c\sum J_n^2`$ for the second derivative: near 0 Kappeler–Maspero–Molnar–Topalov [KMMT, (1.8)], on an open dense set of actions Kappeler–Molnar [KMol, Theorem 1.3], at all finite-gap actions and in a neighbourhood of every compact set of them Huang [H, Theorem A.1, Corollary A.6]. For finitely many open gaps the Hessian in the directions of these gaps is non-degenerate (Krichever, Bobenko–Kuksin, as reported in [KK, page 4]; Bikbaev–Kuksin, as reported in [HK, Lemma 3.11]) and therefore negative definite [KK, pages 4, 5]. So for such actions Theorem 4 was known. The tools of Proposition 4.3 are known, too. The function $`Y`$, the derivative of the quasi-energy at fixed quasi-momentum, is the tool in the proof of Krichever's non-degeneracy theorem in [Bi2, pages 50–52]; the idea is credited there to Krichever, the elementary form of the proof to Bikbaev and Kuksin. The first part of (4.6) is a case of Krichever's residue formula [Kr, Theorem 7.7, (7.50)] (there $`dE=dp`$, $`Q=\lambda`$; two derivatives in the direction of the actions, one with respect to the KdV time). For the KdV equation Huang [H, Proposition A.4] has a formula for the Hessian at finite-gap actions which on the support of $`I`$ is equivalent to it and which also contains the directions of the closed gaps, and he proves coercivity there [H, Theorem A.1] (unrefereed preprint; both statements are in version 1 of 25 October 2026; I found (4.6) independently, the priority is his). The count of zeros in Step 5, which gives $`r_n\le0`$, is the argument with which Bikbaev (preprint, Ufa 1988) and, independently, Levermore proved the strict hyperbolicity of the Whitham equations of KdV (both as reported in [Bi1, page 24]); it is written out for the sinh-Gordon equation in [Bi1, pages 26, 27]. That a Hamiltonian perturbation moves the actions essentially only along resonances, and that convexity excludes such a drift, is the classical idea of Nekhoroshev's theorem in finite dimension. There the second step uses the conservation of the energy. Here it is replaced by 1.4: at almost every time each resonance that is present is kept to first order. The conservation laws are those of Miura, Gardner and Kruskal, and of the Lax pair of BO. The example in the remark of Section 0 is Nekhoroshev's $`h=I_1^2-I_2^2`$ (as reported in [BN, Appendix B.1]). That only directions tied to integer vectors matter, as in (H2′), is known in finite dimension: Morbidelli and Guzzo for $`I_1^2-\alpha I_2^2`$, Niederman for the class of "Diophantine Morse" functions (both as reported in [BN, Appendix B.1]). Curves of actions that move only along the resonances of their own frequency are described, for finite dimension, in [B, Section 1.4].

*Closest known stability results.* For KdV with local Hamiltonian perturbations, Kuksin [Ku08, Theorem 2] (joint work with Kappeler) states that the actions change by $`o(1)`$ up to the time $`\varepsilon^{-1}`$ if $`I_j(u_0)=0`$ for $`j>n`$ and the $`L^2`$ norm of $`u_0`$ is small; he adds that this holds up to $`\varepsilon^{-a}`$ with some $`a>1`$. An unpublished draft of Kappeler and Kuksin (2009) has rates for compact families of finite-gap data near 0, under assumptions on the perturbation and the solution, and splits the increment of the actions into a vector in a resonance space and a remainder (both as reported in [H, Section 1.3]). For smoothing Hamiltonian perturbations and typical data, stability up to times of order $`\varepsilon^{-1}`$ follows from the averaging theorems of Huang [Hu13, Theorem 0.2], [Hu15, Theorem 0.2], see [HK, Section 4.6]. Huang [H]: stability of all actions, with rates, up to $`T_0/\varepsilon`$ for KdV when the data are close to a compact family of finite-gap tori, under analytic perturbations; also up to $`S(\varepsilon)/\varepsilon`$ with some $`S(\varepsilon)\to\infty`$ for data that approach the tori as $`\varepsilon\to0`$ [H, Corollary 7.6], and, under additional uniform hypotheses, up to $`\varepsilon^{-1-\alpha}`$ with some $`\alpha>0`$ [H, Corollary 6.5]. Kappeler–Montalto [KMo]: time $`\varepsilon^{-2}`$ near non-resonant finite-gap tori of KdV. Bambusi–Gérard [BG]: exponentially long times for BO near finite-gap tori, for perturbations analytic from the energy space to itself. Small data: Bernier–Grébert, Yuan–Zhang, Yang–Zeng (as reported in [H, Section 1.3]).

*New, as far as I know* (search in arXiv, Crossref and OpenAlex on 31 December 2026), apart from two parallel notes, Parts 10A and 10B: Theorem 1 with its proof; Theorems 2 and 3 for all smooth data; in Section 4 the inequality $`r_n\le-12m_n`$, the inequality (4.12) for infinitely many open gaps, and the strict concavity on all of $`E_3^+`$.

Theorems 1 to 3 were proved independently and at the same time in Part 10B (Theorems 19 and 21, `NOTE-PART-10B.md`). The strict concavity was proved independently and at the same time in Part 10A (Theorem 18, `NOTE-PART-10A.md`), in a stronger form: $`d^2H^*(I)[h,h]\le-c(M)\sum h_n^2`$ for all $`I\in\ell^2_+`$ with $`\sum I_n^2\le M^2`$ and all $`h\in\ell^2`$, where $`H^*`$ is $`H`$ minus its linear part at 0. For finitely many open gaps both proofs use the same identity and the same argument for the signs ((4.6) is (53.3) with (53.4) there); the passage to infinitely many open gaps is different. (I have read neither of the two notes; the comparison with Part 10A is taken from [A3, Sections 2 and 6].)

[KMMT, Introduction] (2015): "The problem whether $`H^*`$ is strictly concave on all of $`\ell^2_+(ℕ)`$ is still open" ("strictly concave" means there a bound $`-c\sum J_n^2`$, see [KMMT, (1.8)]). By Theorem 4, $`H^*`$ is a strictly concave function on the dense convex subset $`E_3^+=\ell^{3,1}_+`$, the actions of the $`H^1`$ potentials. The bound $`-c\sum J_n^2`$, $`J\in\ell^2`$, is not proved here; it is Theorem 18 of Part 10A.

## 7. Sources

Read in the arXiv version given here ([Bi1] and [Bi2]: in the scans given there), at the places cited, except [Ku08], which I did not open. The sources that are used in the proof, [KMMT], [GK], [GKT] and [Mol], are published in refereed journals; [H] is a preprint, [Ku08] is in a proceedings volume, [B] in an encyclopedia. Results marked "as reported in" I know only from the source named there.

- [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, arXiv:1502.05857v1 (20 February 2015); Comm. Math. Phys. 346 (2016), 191–236. Used: Theorem 2.2 (Birkhoff map), Theorem 2.3(iii), (2.4)–(2.6), (4.1)–(4.3), Lemmas 4.1–4.4, proof of Lemma 4.6(i). Theorems 2.2, 2.3 are quoted there from T. Kappeler, C. Möhr, P. Topalov, Selecta Math. 11 (2005), 37–98, which I did not open.
- [GK] P. Gérard, T. Kappeler, *On the integrability of the Benjamin–Ono equation on the torus*, arXiv:1905.01849v2 (4 November 2019); Comm. Pure Appl. Math. 74 (2021), 1685–1747. Used: Theorem 1, Remark 1.2(i), (3.13), Corollary 3.1, Proposition 5.1, Corollary 7.1, Proposition 8.1.
- [GKT] P. Gérard, T. Kappeler, P. Topalov, *On the analyticity of the nonlinear Fourier transform of the Benjamin–Ono equation on T*, arXiv:2109.08988v1 (18 September 2021); Selecta Math. 31 (2025), no. 3, article 57, DOI 10.1007/s00029-025-01053-6. Used: Theorem 1.1.
- [KMol] T. Kappeler, J.-C. Molnar, *On the extension of the frequency maps of the KdV and the KdV2 equations*, arXiv:1605.06690v1 (21 May 2016); published as *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C Anal. Non Linéaire 35 (2018), 101–160. Not used in the proof.
- [HK] G. Huang, S. Kuksin, *KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (23 October 2013); Nonlinearity 27 (2014), R61–R88. Lemma 3.11, and Sections 4.1 and 4.6 with Problem 4.18; not used in the proof.
- [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as function of actions*, arXiv:1110.4475v1 (20 October 2011); J. Dyn. Control Syst. 22 (2016), 661–682. Not used in the proof.
- [H] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026); numbers refer to this version, the first one is of 25 October 2026. Unrefereed preprint; not used in the proof.
- [BG] D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, arXiv:2312.02833v1 (5 December 2023); Math. Z. 307 (2024), article 54. Not used in the proof.
- [KMo] T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, arXiv:2009.02721v2 (29 March 2021); Comm. Math. Phys. 385 (2021), 1871–1956. Not used in the proof.
- [Mol] L. Molinet, *Global well-posedness in $`L^2`$ for the periodic Benjamin–Ono equation*, arXiv:math/0601217v2 (2 July 2008); Amer. J. Math. 130 (2008), no. 3, 635–683. Used: Remark 1.1 (the equation is normalized differently there).
- [Ku08] S. Kuksin, *Three theorems on perturbed KdV*, in: Hamiltonian Dynamical Systems and Applications (W. Craig, ed.), Springer 2008, 85–92, DOI 10.1007/978-1-4020-6964-2_5. Not opened; Theorem 2 as reported in [H, Section 1.3]. Not used in the proof.
- [Hu13] G. Huang, *An averaging theorem for a perturbed KdV equation*, arXiv:1301.1585v1 (8 January 2013); Nonlinearity 26 (2013), no. 6, 1599–1621. Introduction with Theorem 0.2. Not used in the proof.
- [Hu15] G. Huang, *On longtime dynamics of perturbed KdV equations*, arXiv:1310.5462v2 (6 December 2013); J. Dyn. Control Syst. 21 (2015), no. 3, 379–400. Introduction with Theorem 0.2 and Remark 0.3, and the end of Section 3.1. Not used in the proof.
- [BN] A. Bounemoura, L. Niederman, *Generic Nekhoroshev theory without small divisors*, arXiv:0912.3725v2 (8 November 2010); Ann. Inst. Fourier 62 (2012), no. 1, 277–324. Appendix B.1. Not used in the proof.
- [B] P. Bernard, *Hamiltonian Systems: Stability and Instability Theory*, arXiv:0807.1596v1 (10 July 2008); Encyclopedia of Mathematical Physics (2006), 631–636. Section 1. Not used in the proof.
- [Kr] I. M. Krichever, *The $`\tau`$-function of the universal Whitham hierarchy, matrix models and topological field theories*, arXiv:hep-th/9205110v1 (29 May 1992); Comm. Pure Appl. Math. 47 (1994), no. 4, 437–475. Theorem 7.7 (page 32). Not used in the proof.
- [Bi1] R. F. Bikbaev, *Hyperbolic Whitham systems and integrable equations* (Russian), Zap. Nauchn. Semin. LOMI 180 (1990), 23–35 ([scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502657707/LOG_0010.pdf)); English translation: J. Math. Sci. 68 (1994), no. 2, 177–185. Pages 23, 24, 26, 27 of the Russian text. Not used in the proof.
- [Bi2] R. F. Bikbaev, *On the local coordinates on the manifold of finite-gap solutions of the KdV equation* (Russian), Zap. Nauchn. Semin. POMI 210 (1994), 47–56 ([scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN502834420/LOG_0013.pdf)); English translation: J. Math. Sci. 83 (1997), no. 2, 191–197. Pages 47 and 50–52 of the Russian text. Not used in the proof.
- Not opened: C. D. Levermore, *The hyperbolic nature of the zero dispersion KdV limit*, Comm. Partial Differential Equations 13 (1988), no. 4, 495–514 (quoted from [Bi1]); R. F. Bikbaev, S. B. Kuksin, *On the parametrization of finite-gap solutions by frequency and wavenumber vectors and a theorem of I. Krichever*, Lett. Math. Phys. 28 (1993), no. 2, 115–122 (quoted from [HK] and [Bi2]).
- Not opened either, and an inequality like $`r_n\le-12m_n`$ for finitely many open gaps could be there: R. F. Bikbaev, *Nondegeneracy of amplitude-frequency modulation for finite-gap solutions of integrable nonlinear equations*, Mat. Zametki 59 (1996), no. 1, 53–61 (English: Math. Notes 59 (1996), no. 1, 39–44); *Algebro-geometric inequalities arising in perturbation theory: The nonlinear Schrödinger equation*, Algebra i Analiz 5 (1993), no. 4, 67–82 (English: St. Petersburg Math. J. 5 (1994), no. 4, 719–732); *The frequency map for the integrable nonlinear Schrödinger equation and geometry of zeros of Abelian differentials*, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12. (Added on 31 December 2026; this note is not by the author of the proof. The author of `NOTE-PART-10A.md` has read the first two papers in a machine-read text of the Russian originals; such an inequality is not there. See Part 10C, `NOTE-PART-10C.md`, 59.4, comment 2.)

*Parallel notes.* Part 10A is `NOTE-PART-10A.md`, Part 10B is `NOTE-PART-10B.md`. I have read neither of them (see Section 6).

*Audit reports.* [A1], [A2] and [A3] are the three audit reports on an earlier version of this text, of 31 December 2026, written by other AI agents (`AUDIT-INDEPENDENT-PROOF-PART-10B-1.md`, `-2.md`, `-3.md`). [A1] covers Sections 0, 1, 3.1–3.3 and 5–7, [A2] Sections 2 and 3.4, [A3] Section 4 and the sentences on it in Sections 0, 5 and 6. The verdict is "valid" in [A2] and "valid with minor fixes" in [A1] and [A3]. The fixes are carried out here. They concern credits, references and wording; no theorem, no constant and no step of a proof has changed.

No step of the proofs rests on an unrefereed text.

## 8. Steps that deserve special attention

1. Section 1.3 (iv), (v): the order of the limits is $`j\to\infty`$, then $`r\to0`$, then $`c\to0`$, then $`L\to\infty`$; $`r_c`$ depends on $`c`$ and $`L`$.
2. (H3) for unbounded $`\xi\in E^*`$ (Lemma 3.1): only the continuity of $`F`$ and $`g`$ on the compact set $`B`$ is used, no differentiability along the flow of an infinite sum.
3. Lemma 2.4 with only the $`H^2`$ norm as a coefficient, in particular the count of orders for BO in Proposition 2.6.
4. The use of [GKT, Theorem 1.1] and [KMMT, Theorem 2.2(ii)]: $`\Phi:H_0^m\to h_{m+1/2}`$ is a $`C^1`$ diffeomorphism for $`m=0,1,2,p-1`$.
5. The behaviour at the gap edges in the contour identities of Proposition 4.3, and the passage to infinitely many open gaps in 4.4 (c).

*Numerical sanity checks* (floating point, not part of the proof; the programs are in the folder `checks/part-10B-second`): for potentials with two or three open gaps the second difference of $`H`$ agrees with formulas (4.10) and (4.6) in 20 digits, and $`r_n\le-12m_n`$ holds (for one open gap both sides are equal); for a cosine polynomial $`q`$ of degree 12 (gaps with $`n\le12`$ resolved, the others negligible) and four directions $`h`$ the left side of (4.12) is larger than the right side by 0.7 per cent; the energies of Propositions 2.5, 2.6 are conserved for the unperturbed equations; (2.2) holds as a polynomial identity; for BO, $`|dℰ(u)[\partial_x(f(x,u))]|/A^2`$ stays bounded for data with a high-frequency part; in a simulation of the perturbed BO equation up to the time $`1/\varepsilon`$ the largest value of $`\sum n|I_n(t)-I_n(0)|`$ is 0.120, 0.062, 0.030, 0.015, 0.007 for $`\varepsilon=0.2,0.1,0.05,0.025,0.0125`$, while with a friction term of size $`\varepsilon`$ instead of $`\varepsilon\,\partial_x\big(f(x,u)\big)`$ it is 0.107 for every $`\varepsilon`$.
