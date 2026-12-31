*Part 2 of 3 of the note [`NOTE-NON-DEGENERACY-ODD-POWERS.md`](NOTE-NON-DEGENERACY-ODD-POWERS.md) (Sections 3 to 6). Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build); not refereed, and no human has checked it. The first part contains the statements, the notation, the table of contents, and what was audited; [C] is `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md`. For the display on GitHub many simple formulas are written as plain text here.*

# P165 - The non-degeneracy condition (N*) for odd powers p >= 5 (Sections 3 to 6)

## 3. The solution Z if (N\*) fails

Let u be typical and suppose that (N\*)$`_{\theta,L,\sigma}`$ fails for u. In 3.1 to 3.4 all norms are global (on $`𝕋_L`$); in 3.5 we localise.

### 3.1. Normalisation
There is Y such that Z<sub>Y</sub> violates (N\*). Let $`𝖬^2=\sum_j\|PZ_Y(t_j^-)\|^2>0`$ and $`𝗃_j=Z_Y(t_j^-)-Z_Y(t_j^+)\in\mathrm{ran}\,P`$. Then $`\|P_{\le K}Z_Y(0)\|+\sum_j\|𝗃_j\|\le CJ^{1/2}N\theta^{-\sigma}𝖬\le CN^3\theta^{-\sigma}𝖬`$ (here and in (3.1) $`P_{\le K}`$ is the sharp projection $`P+P_c`$). For $`t_{j-1}<t<t_j`$ let $`\tilde Z(t)=Z_Y(t)-𝖩(t)`$, $`𝖩(t)=\sum_{i\ge j}S(t-t_i)𝗃_i`$. Z̃ is continuous, $`\tilde Z(T)=0`$, and $`i\tilde Z_t+\tilde Z_{xx}-V_0\tilde Z=A_u\tilde Z+A_u𝖩`$. Let $`\lambda_*=T^{-1}\log N`$, let t<sub>0</sub> be a point where $`e^{-\lambda_*t}\|P\tilde Z(t)\|`$ is maximal and $`Z=\tilde Z/\|P\tilde Z(t_0)\|`$. Since $`e^{\lambda_*T}=N`$ we get $`𝖬\le CN^3\|P\tilde Z(t_0)\|`$. By (0.2), $`K=\theta^\sigma\ge M^{1000}`$, hence with $`r=A_u𝖩/\|P\tilde Z(t_0)\|`$
```math
iZ_t+Z_{xx}-V_0Z=A_uZ+r,\quad Z(T)=0,\quad\|r(t)\|_{H^{1/2}}+\|P_{\le K}Z(0)\|\le K^{-1}N^{10}\le M^{-900},\qquad(3.1)
```
```math
\|PZ(t_0)\|=1,\qquad\|PZ(t)\|\le e^{\lambda_*(t-t_0)}\le N.\qquad(3.2)
```

**Bounds of all modes.** We use Lemma 2 of [C] with N from (0.1) and with $`𝔩^C`$ in place of $`\theta^{C_p\kappa}`$. (Its proof needs only $`N^{-3/5}𝔩^C\le N^{-1/2}`$, $`N^{-1/5}𝔩^C\le N^{-1/10}`$ and $`\tau𝔩^C\le N^{-3}`$; see Section 10.) Let $`\kappa_0=(c'')^2`$. (In [C] the lemma is stated for $`0\le s\le\frac12-\kappa`$. Its proof works for every fixed $`s<\frac12`$, with the constant $`C/(\frac12-s)`$ in (2.1) of [C].) The backward version of (b) with $`s=\frac12-\kappa_0`$ gives $`\sup_t\|Z(t)\|_{H^{1/2-\kappa_0}}\le N𝔩^C\cdot N\leq N^3`$, so for all dyadic k
```math
\|P_kZ(t)\|\le CN^3k^{-\frac12+\kappa_0},\qquad\|P_k(A_uZ+r)(t)\|\le N^4k^{-\frac12+\kappa_0}.\qquad(3.3)
```
(For the second bound: $`P_k(VZ)=P_k(V_{<k/16}Z_{\sim k})+P_k(V_{\ge k/16}Z)`$ and $`|V_{\ge k/16}|\lesssim k^{-1/2}𝔩`$.) In particular $`\|P_{>K}Z(0)\|_{H^{2/5}}\le K^{-1/20}N^3`$, and with (3.1) $`\|Z(0)\|_{H^{2/5}}\le M^{-40}`$: *all* modes of Z(0) are small. Now the forward versions of (a) and of (b) with $`s=\frac25`$, applied on $`[0,t]`$, give
```math
\|Z(t)\|\le𝔩^Ce^{\lambda_*(t-t_0)},\qquad\|P_{>N^4}Z(t)\|\le N^{-1/2}e^{\lambda_*(t-t_0)}\qquad(0\le t\le T).\qquad(3.4)
```
As $`\|\partial_tPZ\|\le N^4`$, we have $`N^{-5}\le t_0\le T-N^{-5}`$ and $`\|PZ(t)\|\ge\frac34`$ for $`|t-t_0|\le N^{-6}`$. Now we replace t<sub>0</sub> by the nearest point of the grid $`N^{-20}ℤ`$ and do not change Z. The statements of the last sentence remain true, and (3.2), (3.4) hold with an additional factor 2 (and $`\|PZ(t_0)\|\ge\frac34`$ in place of = 1).

### 3.2. Windows
**Lemma 3.1.** *For all intervals $`I\subset\{M_-\le|k|\le M_+\}`$ with $`W\le|I|\le M^{c''}W`$: $`\|Z_I\|_X+\|P_I(A_uZ+r)\|_{L^2_{tx}}\lesssim_+|I|^{1/2}M^{-1}`$. For $`|I|=W`$ this is a.*

*Proof.* Let $`\ell=|I|`$ and for $`0\le i\le10`$ let $`𝔪_i`$ be the supremum of $`\|Z_{I'}\|_X`$ over the intervals I′ of length ℓ in $`\{(1-\frac i{20})M_-\le|k|\le(1+\frac i{20})M_+\}`$; by (3.3) $`𝔪_{10}\lesssim_+M^{-1/2}`$. In the following $`𝔪=𝔪_{i+1}`$ and I is one of the intervals of $`𝔪_i`$. Since $`Z(T)=0`$, $`\|Z_I\|_X\le C\|P_I(A_uZ+r)\|_{X'}`$. We expand $`A_uZ=(V-V_0)Z+U\bar Z`$ in products of waves. The small constant in the threshold $`cM_-`$ below is smaller than the constants c, c′ in the proof of Lemma 2.2; since $`\ell\le M^{c''}W\ll cM_-`$, the following list is complete. (1) $`(V-V_0)Z_{k}`$ with a transfer $`|j|\le\ell`$: $`\lesssim_+M^{-1/4}𝔪`$ by the proof of Lemma 2.2. (2) Transfer $`|j|\sim j_0\in[\ell,4pcM_-]`$ by waves of u with frequencies $`\le cM_-`$: the norm of the operator is $`\lesssim_+(Mj_0)^{-1/2}`$, and Z is restricted to a window of length $`Cj_0`$, whose norm is $`\le C(j_0/\ell)^{1/2}𝔪`$. Together $`\lesssim_+(M\ell)^{-1/2}𝔪`$. (3) A wave u<sub>x</sub> with $`x\ge cM_-`$, all other waves of u $`\le cM_-`$ and Z<sub>k</sub>, $`k\le cM_-`$: let y be the largest frequency of the other waves of u. u<sub>x</sub> is restricted to a window of length $`C\max(\ell,k,y)`$ and has the amplitude $`\lesssim_+\max(\ell,k,y)^{1/2}M^{-1}`$, the others give $`y^{-1/2}\|Z_k\|_{L^2_{tx}}\lesssim_+(yk)^{-1/2}`$. The product is $`\lesssim_+\ell^{1/2}M^{-1}`$. (4) Two waves $`\ge cM_-`$ of u, or one such wave and Z<sub>k</sub>, $`k\ge cM_-`$: $`\lesssim_+M^{-1}`$. (5) $`U\bar Z_k`$, $`k\ge cM_-`$, all waves of U $`\le cM_-`$: non-resonant, $`\lesssim_+M^{-1}\cdot M^{-1/2}`$. So $`𝔪_i\le M^{-1/5}𝔪_{i+1}+C\ell^{1/2}M^{-1}M^{Cc''}`$, and after ten steps the first claim follows. For the L<sup>2</sup> norm of $`P_I(A_uZ)`$ only (1), (2) and (5) change; they are bounded by $`𝔩^C𝔪`$ and $`j_0^{-1/2}(j_0/\ell)^{1/2}𝔪`$ (windows around I, resp. around −I for (5)). □

### 3.3. Phases
(The function V<sup>♭</sup> depends on Λ<sub>6</sub>. The choice of Λ<sub>6</sub> in 3.5 uses only (3.3), so it can be made here; moreover Lemmas 3.2 to 3.4 hold for all $`\Lambda_6\in[M^{2-2c_1},2M^{2-2c_1}]`$ with the same constants.) Let $`p=𝖮u`$, $`z=𝖮Z`$ (frequencies $`\le2n_1`$), $`m_0=M^{-1+c/2}`$ and
```math
v'=P_{\le m_0}\big[2\,\mathrm{Re}(\partial_zV^\flat(p)\,z)\big],\qquad\alpha_i^T(t,x)=\int_t^Tv'(s,x+2k_i(s-t))ds,\quad\alpha_i^0(t,x)=\int_0^tv'(s,x-2k_i(t-s))ds,\qquad(3.5)
```
$`k_i=iM`$ for $`i\in\{6,-2,3,7\}`$, $`\beta=\alpha^0_6+\alpha^0_{-2}+\alpha^0_3-\alpha^0_7`$. All these functions are real and have frequencies $`\le2m_0`$.

**Lemma 3.2.** *With a constant C<sub>1</sub> depending only on p, T: $`\|v'(t)\|\le C_1e^{\lambda_*(t-t_0)}`$, $`\|\beta(t)\|+\|\beta(t)p(t)\|\le C_1\lambda_*^{-1}e^{\lambda_*(t-t_0)}`$. For large θ and* $`|t-t_0|\le N^{-6}`$
```math
\mathrm{Re}\int\overline{PZ}\,\big(z+\tfrac i2\beta p\big)dx\ge\tfrac12.\qquad(3.6)
```

*Proof.* The kernel of $`P_{\le m_0}`$ is bounded by a positive function $`\kappa^+=m_0\kappa_1(m_0\cdot)`$ with a Schwartz function κ<sub>1</sub> (periodised). Write $`z=PZ+z^{(2)}`$. By the Cauchy-Schwarz inequality $`|P_{\le m_0}(\partial_zV^\flat(p)PZ)|^2\le(\kappa^+*|\partial_zV^\flat(p)|^2)(\kappa^+*|PZ|^2)`$, and $`\kappa^+*|\partial_zV^\flat(p)|^2\le C`$ by (T2) and (T1): split $`G-c_G`$, $`G=|\partial_zV^\flat(p)|^2`$, into dyadic parts and use $`|\kappa^+*P_mG|\le C_n(m_0/m)^n\sup|P_mG|`$ for $`m\ge m_0`$. $`z^{(2)}`$ has only frequencies > N; in $`P_{\le m_0}(\partial_zV^\flat(p)z^{(2)}_k)`$, $`k\geq N/2`$ dyadic, only the part of $`\partial_zV^\flat(p)`$ with frequencies ∼ k matters, which is $`\le k^{-1/2}𝔩`$. So this contributes $`\le N^{-1/2}𝔩^C\|Z(t)\|\le N^{-1/4}e^{\lambda_*(t-t_0)}`$. With (3.2) we get the bound of v′, and by integration that of β. $`|\beta|^2`$ has frequencies $`\le4m_0`$, so $`\|\beta p\|^2=\int|\beta|^2P_{\le8m_0}(|p|^2)\le C\|\beta\|^2`$ by (T2). Since $`P𝖮=P`$, $`\mathrm{Re}\int\overline{PZ}z=\|PZ\|^2\ge\frac9{16}`$, and $`C_1\lambda_*^{-1}\to0`$. □

**Lemma 3.3.** *Let I be the interval with centre k<sub>i</sub> and length $`\ell\in[W,1000W]`$, $`i\in\{6,-2,3,7\}`$. Then $`\sup_t\|Z_I(t)-i\alpha_i^T(t)u_I(t)\|\lesssim_+aM^{-c/16}`$, and $`\sup_t\|\alpha_i^T(t)+\alpha_i^0(t)\|\lesssim_+M^{-c/16}`$.*

*Proof.* *Step 1:* $`\|P_I(A_uZ)-v'u_I\|_{X'}\lesssim_+aM^{-c/16}`$. The products of the types (1), (2), (4), (5) of the proof of Lemma 3.1 are $`\lesssim_+aM^{-1/4}`$. Type (3): the part that is linear in $`u_x^{(\pm)}`$. Let $`n_2=M^{c/8}`$. If one of the other waves of u has a frequency $`y\ge n_2`$ or if $`k\ge n_2`$, the bound in (3) is $`\lesssim_+\ell^{1/2}M^{-1}n_2^{-1/2}`$ (if y or k is the largest of $`\ell,k,y`$, it is $`\lesssim_+M^{-1}`$). If all other waves are $`\le n_2`$: the part with $`\bar u_x`$ is non-resonant with a phase $`\ge M^2`$. The part with u<sub>x</sub> is $`[\partial_zV\,Z+\partial_zU\,\bar Z]u_x=2\mathrm{Re}(\partial_zVZ)u_x`$, because $`\partial_zU=\partial_{\bar z}V`$ and V is real. In the part of $`2\mathrm{Re}(\partial_zVZ)`$ with frequencies $`|j|\ge m_0`$ the time frequencies of the slow waves add up to $`\le Cn_2^2=CM^{c/4}`$, and the phase of the transfer is $`\ge M|j|\ge M^{c/2}`$. Lemma 2.1 with $`F=Z_k`$ (this is also what is meant by (2.4) in the proof of Lemma 3.4), with the wave u<sub>x</sub> of amplitude $`\lesssim_+a`$ and $`\|Z_k\|_{X}\lesssim_+1`$, gives $`\lesssim_+aM^{-c/4}`$ [if H has the high modulation we use $`\|Z_ku_x\|_{L^2}\lesssim_+a`$; if Z<sub>k</sub> has it, $`\|(i\partial_t+\partial_x^2-V_0)Z_k\|_{L^2}\lesssim_+1`$]. The part $`|j|\le m_0`$ is $`v'u_x`$, up to terms with a wave $`\ge n_2`$, which were treated, the commutator of P<sub>I</sub> with v′, which is $`O(m_0/W)`$, and the error from the replacement of V<sub>θ</sub> by V<sup>♭</sup>, which is $`\lesssim_+\Lambda_6^{-1}\|Z_{\le n_2}u_x\|_{L^2_{tx}}\lesssim_+\Lambda_6^{-1}a`$. *Step 2.* By Step 1 and $`Z(T)=0`$, $`\|Z_I-W_I\|_X\lesssim_+aM^{-c/16}`$ for $`W_I(t)=i\int_t^TS(t-s)v'(s)u_I(s)ds`$. Write $`u_I(s)=S(s-t)u_I(t)+D_t(s)`$. On an interval Q′ of length M we have $`\sup_{Q'}|v'(s)|^2\lesssim_+m_0\|v'(s)\|^2_{L^2(Q'_*)}`$ ($`Q'_*`$: the $`M^{1+c''}`$-neighbourhood, up to tails), so by (2.11) $`\|v'(s)D_t(s)\|\lesssim_+(m_0M)^{1/2}aM^{-1/4}\|v'(s)\|\lesssim_+aM^{-1/5}`$. Finally
```math
S(-\tau)e^{ijx}S(\tau)e^{ikx}=e^{i(k+j)x}e^{2ik_ij\tau}e^{i\tau(2(k-k_i)j+j^2)} .
```
Without the last factor we get exactly $`i\alpha^T_i(t)u_I(t)`$. The exponent of the last factor is $`\le C(\ell+m_0)m_0\lesssim_+M^{-c/2}`$; expanding it in a power series, the n-th term is bounded in L<sup>2</sup> by $`\frac{C^n}{n!}\|D^nv'\|\,\sup|(D-k_i)^nu_I|`$ and similar products, hence by $`\frac{(C\ell m_0)^n}{n!}N^Ca𝔩`$. This proves the first claim. *Step 3.* At t = 0 we have $`\|Z_I(0)\|\le M^{-40}`$, so $`\|\alpha_i^T(0)u_I(0)\|\lesssim_+aM^{-c/16}`$. $`|\alpha^T_i(0)|^2`$ has frequencies $`\le4m_0`$, and by (T3) $`P_{\le8m_0}(|u_I(0)|^2)=𝔼|u_I(0)|^2+O_+(M^{-1}m_0^{1/2}a)\ge ca^2`$. Here $`𝔼|u_I|^2\ge(2\pi L)^{-1}\sum_{n\in I}𝔼|u_n|^2\ge cWM^{-2}`$, since by (1.10) of [C] $`𝔼|u_n|^2=\langle n\rangle^{-2}(2-𝔼[\overline{h_n}u_n])`$ with $`h=\nabla𝒱(u)`$ and $`|𝔼[\overline{h_n}u_n]|\le(𝔼|h_n|^2)^{1/2}(𝔼|u_n|^2)^{1/2}\leq(\log\theta)^C\langle n\rangle^{-1}`$; the bound $`𝔼|h_n|^2\le(\log\theta)^C`$, n ≠ 0, is Lemma 1.1 (b) with $`K=(2\pi L)^{-1/2}e^{-inx}`$. So $`\|\alpha_i^T(0)\|\lesssim_+M^{-c/16}`$. By (3.5) $`\alpha_i^T(t,x)+\alpha_i^0(t,x)=\alpha_i^T(0,x-2k_it)`$. □

### 3.4. Fast pairs
Let $`h=(\Pi-P^\flat)u`$, $`Z_h=(\Pi-P^\flat)Z`$ be the fast parts and $`𝖤_Z=2\,\mathrm{Re}(\bar hZ_h)`$. Let $`m'=M^{-1+c_1}`$, $`j_*=M^{3c_1}`$. The following cancellation is needed in Section 6.

**Lemma 3.4.** $`\|P_{\le j_*}𝖤_Z\|_{L^2_{tx}}\lesssim_+\Lambda_6^{-1}M^{-\frac12+c_1}`$ *for all $`\Lambda_6\in[M^{2-2c_1},2M^{2-2c_1}]`$ (global norm).*

*Proof.* Let $`h_g,Z_{h,g}`$ be the dyadic parts, $`g\ge\Lambda_6/2`$. Pairs with $`g\ge M^3`$ contribute $`\le\sum_g g^{-\frac12}𝔩\,N^3g^{-\frac12+\kappa_0}\lesssim_+M^{-3+c''}`$. Let $`g\le M^3`$, and let $`v'_1=P_{\le m'}[2\,\mathrm{Re}(\partial_zV_\theta(\Pi u)\Pi Z)]`$; this is a real function with $`\|v_1'(t)\|\le N𝔩^C`$.
*Step 1:* $`\|P_g(\Pi-P^\flat)A_uZ-v_1'h_g\|_{X'}\lesssim_+g^{-\frac12}\big(g^{-\frac14}+(gm')^{-\frac12}\big)`$. By Lemma 2.2 the contribution of Z<sub>k</sub>, $`g/8\le k\le8g`$, to $`A_uZ`$ is $`\lesssim_+g^{-\frac14}g^{-\frac12}`$ (its proof works also for $`M^3\le k\le8M^3`$). For $`k\ge8g`$ there is a wave of u with a frequency $`\ge k/(8p)`$, and with (3.3) the contribution is $`\lesssim_+k^{-\frac12}\cdot k^{-\frac12+\kappa_0}`$, in sum $`\lesssim_+g^{-\frac34}`$. Let $`k\le g/8`$; then there is a wave $`u_{y_1}`$ with $`y_1\ge cg`$. If there is a second one with $`y_2\ge cg`$, the amplitude is $`\lesssim_+g^{-1}`$. Otherwise, if $`u_{y_1}`$ is conjugated, the phase is $`\ge g^2/8`$ and (2.4) gives $`\lesssim_+g^{-1}g^{-1/2}`$. If it is not conjugated, the coefficient is $`2\mathrm{Re}(\partial_zVZ)`$ as in Lemma 3.3. Its part with frequencies $`|j|\sim j_0\ge m'`$ gives $`\lesssim_+(gj_0)^{-\frac12}g^{-\frac12}`$: by (2.4), if all slow waves y of u and k satisfy $`y^2,k^2\le cgj_0`$; if one of them does not, there are two of them $`\geq c(gj_0)^{1/2}`$ (or one of them has a frequency $`\ge c'g`$; then the amplitudes give at once $`\lesssim_+g^{-\frac12}g^{-\frac12}`$, which is enough), and their amplitudes give $`(gj_0)^{-1/2}`$, with $`\|Z_k\|\lesssim_+k^{-1/2}`$. The part $`|j|\le m'`$ is $`v_1'u_{y_1}`$ up to terms with two waves ≥ cg; and $`[P^\flat,v_1']`$ is $`O(m')`$ and acts only on the waves of the transition region.
*Step 2.* So $`Z_{h,g}=W_g+Z'_g`$ with $`W_g(t)=i\int_t^TS(t-s)v_1'(s)h_g(s)ds`$ and $`\|Z'_g\|_X\lesssim_+g^{-\frac12}(g^{-\frac14}+(gm')^{-\frac12})\lesssim_+g^{-\frac12}M^{-\frac12+\frac{c_1}2}`$. As in Step 2 of the previous proof (now with m′ in place of m<sub>0</sub>), $`\|W_g(t)-i𝖺(t)h_g(t)\|\lesssim_+(m'M)^{\frac12}g^{-\frac12}(g^{-\frac14}+W^{-\frac12})\lesssim_+g^{-\frac12}M^{-\frac12+c_1}`$, where
```math
𝖺(t)=\int_0^{T-t}S(-\tau)\,v'_1(t+\tau)\,S(\tau)\,d\tau\quad\text{is self-adjoint.}
```
Since $`|h|\lesssim_+\Lambda_6^{-1/2}`$, all these errors contribute $`\lesssim_+\Lambda_6^{-1}M^{-\frac12+c_1}`$ to $`𝖤_Z`$.
*Step 3.* It remains $`2\,\mathrm{Re}(\bar Hi𝖺H)=i\big(\bar H\,𝖺H-H\,\overline{𝖺H}\big)`$ with $`H=\sum_{g\le M^3}h_g(t)=\sum_kH_ke^{ikx}`$. Let $`v'_1(t+\tau)=\sum_{j'}v_{j'}e^{ij'x}`$, $`\bar v_{j'}=v_{-j'}`$. The coefficient of $`e^{ijx}`$ in $`\bar H\,S(-\tau)v_1'S(\tau)H`$ is $`\sum H_k\bar H_lv_{j'}e^{i\tau(2kj'+j'^2)}`$, the sum over $`k+j'-l=j`$; the coefficient of $`H\,\overline{S(-\tau)v'_1S(\tau)H}`$ is $`\sum H_k\bar H_lv_{j'}e^{i\tau(2lj'-j'^2)}`$ over the same set. The quotient of the two exponentials is $`e^{-2i\tau j'j}`$. We expand $`1-e^{-2i\tau j'j}`$ in a power series; the n-th term is $`\frac{(-2i\tau)^n}{n!}D^n\big[\bar H\,S(-\tau)(D^nv_1')S(\tau)H\big]`$ up to the sign. So
```math
\|P_{\le j_*}2\,\mathrm{Re}(\bar Hi𝖺H)\|\le\sum_{n\ge1}\frac{(CTj_*m')^n}{n!}\sup|H|\sup_\tau\sup|S(\tau)H|\,N𝔩^C\lesssim_+j_*m'\Lambda_6^{-1}=\Lambda_6^{-1}M^{-1+4c_1}. \qquad\square
```

### 3.5. Choice of Λ<sub>6</sub> and of the block Q
**Λ<sub>6</sub>.** By (3.3) and the maximal function theorem on ℝ (weak type (1,1)), applied to the function which is $`\int_0^T\sum_{|n|\in[k,k+1)}|Z_n(t)|^2dt`$ for $`\frac18M^{2-2c_1}\le k\le8M^{2-2c_1}`$ and 0 for the other k, there is an integer $`\Lambda_6\in[M^{2-2c_1},2M^{2-2c_1}]`$ such that
```math
\int_0^T\|1_{||D|-\Lambda_6|\le w}Z\|^2dt\lesssim_+w\,\Lambda_6^{-2}\qquad\text{for }1\le w\le\tfrac34\Lambda_6.\qquad(3.7)
```

**Q.** Let 𝒬 be a partition of $`𝕋_L`$ into intervals Q with centre x<sub>Q</sub> and length in $`[M,2M]`$, $`(\chi_Q)`$ a corresponding smooth partition of unity on the scale M and $`\varpi_Q(x)=(1+|x-x_Q|/M)^{-1-c''}`$, so that $`\sum_Q\varpi_Q\le C/c''`$. Let I<sub>0</sub> be the interval of length $`2N^{-6}`$ with centre t<sub>0</sub>. By (3.6)
```math
\sum_Q𝖺_Q\ge\tfrac12,\qquad𝖺_Q:=\frac{N^6}2\int_{I_0}\int\chi_Q\,\mathrm{Re}\,\overline{PZ}\big(z+\tfrac i2\beta p\big)dxdt .
```
Let $`𝖽_i\ge0`$, $`i\inℐ`$, be functions on $`[0,T]\times𝕋_L`$ with $`\int\int𝖽_i\le D_i`$ and let $`q_i>0`$, $`\sum q_i\le1`$. *Then there is Q with $`𝖺_Q>0`$ and $`\int\int\varpi_Q𝖽_i\le C(c'')q_i^{-1}D_i𝖺_Q`$ for all i.* (Otherwise $`\sum_{𝖺_Q>0}𝖺_Q<\sum_i\frac{q_i}{C(c'')D_i}\sum_Q\int\int\varpi_Q𝖽_i\le\frac12`$.) We apply this to the following functions; the q<sub>i</sub> are at least $`c(1+\log k)^{-2}`$ for the dyadic families (in (d6) with w in place of k) and constants for the others:

* (d1) $`1_{I_0}|PZ|^2`$ with $`D=CN^{-6}`$, and $`1_{I_0}|P_{>N^4}Z|^2`$ with $`D=CN^{-7}`$ ((3.2), (3.4));
* (d2) $`|P_kZ|^2+|P_k(A_uZ+r)|^2`$ with $`D=N^{9}k^{-1+2\kappa_0}`$, all dyadic $`k\le4\theta`$ ((3.3));
* (d3) $`|Z_I|^2+|P_I(A_uZ+r)|^2`$ with $`D=a^2M^{Cc''}`$ for the intervals I with centre ±νM, $`\nu\in\{2,3,4,6,7,10,16\}`$, and length iW, $`i=1,\dots,1000`$ (Lemma 3.1);
* (d4) for the intervals I with centre k<sub>i</sub> and the lengths in (d3): $`|Z_I-i\alpha_i^Tu_I|^2`$ with $`D=a^2M^{-c/8+Cc''}`$, $`|\alpha_i^T+\alpha_i^0|^2`$ with $`D=M^{-c/8+Cc''}`$ (Lemma 3.3), and $`|v'|^2,|\alpha_i^T|^2,|\alpha_i^0|^2`$ with $`D=N^C`$;
* (d5) $`|P_{\le j_*}𝖤_Z|^2`$ with $`D=\Lambda_6^{-2}M^{-1+2c_1+Cc''}`$ (Lemma 3.4);
* (d6) $`|1_{||D|-\Lambda_6|\le w}Z|^2`$ with $`D=w\Lambda_6^{-2}M^{Cc''}`$, w dyadic, $`1\le w\le\frac12\Lambda_6`$ ((3.7)) [in the smooth version of this projection, with a symbol which is 1 for $`||k|-\Lambda_6|\le w`$ and 0 for $`||k|-\Lambda_6|\ge\frac32w`$];
* (d7) $`T^{-1}|Z(0,x)|^2`$ with $`D=M^{-80}`$ and $`|r|^2`$ with $`D=M^{-1000}`$.

We fix this Q and replace Z by $`𝖺_Q^{-1/2}Z`$ (and $`v',\alpha_i,\beta,𝖤_Z,r`$ accordingly). *From now on Z has this normalisation*, $`𝖺_Q=1`$, and all bounds $`\int\int\varpi_Q𝖽_i\le C(c'')q_i^{-1}D_i\lesssim_+D_i`$ hold. (In (3.10) and in the proof of Lemma 3.5 the first form is used for (d1), (d2), (d4): there only a factor $`C(c'')(1+\log k)^2`$ with $`k\le CN^4`$ is lost, and not $`M^{Cc''}`$.) We write $`\|\cdot\|_{(R)}`$ for the norm of $`L^2([0,T]\times\{|x-x_Q|\le R\})`$. For $`M\le R\le M^4`$ and all dyadic $`k\leq 4\theta`$
```math
\|Z_k\|_{(R)}+\|P_k(A_uZ+r)\|_{(R)}\lesssim_+(R/M)^{\frac12}k^{-\frac12+\kappa_0},\qquad\|\chi_RZ_k\|_X\lesssim_+(R/M)^{\frac12}k^{-\frac12}\ \ (R\ge\max(k,M)M^{c''},\ k\leq M^3),\qquad(3.8)
```
where $`\chi_R=\chi((x-x_Q)/R)`$; the second bound holds even for the norm of X<sup>1</sup>, and it gives $`|Z_k|\lesssim_+(R/M)^{1/2}`$ on $`|x-x_Q|\le R`$ for $`k\leq 2n_1`$. As in (1.1), for $`\Omega\ge\max(1,kM^{c''}/R)`$
```math
\|Q_{\le\Omega}Z_k\|_{(R)}\lesssim_+(R/M)^{\frac12}k^{-\frac12+\kappa_0},\qquad\|Q_{>\Omega}Z_k\|_{(R)}\lesssim_+\Omega^{-1}(R/M)^{\frac12}k^{-\frac12+\kappa_0}\qquad(3.9)
```
(Z is extended to $`t\notin[0,T]`$ by free waves). By (d1), the Cauchy-Schwarz inequality and $`𝖺_Q=1`$
```math
\int_{I_0}\int\chi_Q\big|z+\tfrac i2\beta p\big|^2dxdt\ge cN^{-6}.\qquad(3.10)
```
(Recall from 3.1 that t<sub>0</sub> belongs to the grid $`N^{-20}ℤ`$.)

*Size of the phases.* For $`|x-x_Q|\le M^{1+Cc''}`$, $`i\in\{6,-2,3,7\}`$
```math
|\alpha_i^T(t,x)|+|\alpha_i^0(t,x)|\lesssim_+M^{-\frac12}.\qquad(3.12)
```
Indeed $`|\alpha_i|^2`$ is bounded by $`T\int|v'|^2`$ along a line $`\{x=x_0+2k_is\}`$, and since $`P_{\le m_0}`$ is a convolution in x, by $`C\sup\int|\partial_zV^\flat(p)z|^2`$ along such lines. For a free wave z with frequencies $`\le2n_1\ll M`$ the integral $`\int|z(s,x_0+2k_is)|^2ds`$ is $`\le CM^{-1}\|z\|^2`$ by Plancherel's theorem in s, because $`\frac d{dn}(2k_in-n^2)`$ has the size M (on $`𝕋_L`$ the numbers $`2k_in-n^2`$, $`n\in L^{-1}ℤ`$, have distances $`\ge M/L`$, and L ≥ M). The same holds with $`\|\chi_Rz\|_X\lesssim_+1`$ for z ∈ X, see (3.8).

**Lemma 3.5.** *Let $`S^\flat(z)=\partial_z^3f^\flat(z)`$ and $`𝖠=D_{z+\frac i2\beta p}S^\flat(p)`$, i.e. the derivative of S<sup>♭</sup> at the point $`p(t,x)`$ in the direction $`z+\frac i2\beta p`$. Then $`\int_{I_0}\int\chi_Q|𝖠|^2dxdt\ge N^{-C}`$ and $`\int\int\varpi_Q|𝖠|^2\lesssim_+1`$. Moreover*
```math
𝖠=D_zS^\flat(p)-i\beta S^\flat(p).\qquad(3.11)
```

*Proof.* For f itself $`\partial_z^3f=S(z)=c_qz^{q-2}\bar z^q`$ with $`c_q=(q+1)q(q-1)>0`$, since $`f=z^{q+1}\bar z^q`$ and q ≥ 2. So $`D_aS(z)=c_q\big[(q-2)z^{q-3}\bar z^qa+qz^{q-2}\bar z^{q-1}\bar a\big]`$ and $`|D_aS(z)|\ge c_q|z|^{2q-3}(q-(q-2))|a|=2c_q|z|^{2q-3}|a|`$. (*This is the place where p ≠ 3 is used: for q = 1, S = 0.*) $`f^\flat=e^{(s_\theta+s')\Delta}f`$ has $`|D_aS^\flat(z)-D_aS(z)|\le C\Lambda_6^{-1}(1+|z|)^{p}|a|`$. $`S^\flat(e^{i\tau}z)=e^{-2i\tau}S^\flat(z)`$, so $`D_{iz}S^\flat(z)=-2iS^\flat(z)`$, which is (3.11). Let $`b=z+\frac i2\beta p`$ and let B be the set where $`|p|\le N^{-C_0}`$. By (T5) $`|B\cap I|\le CN^{-C_0}`$ for all unit intervals and all t. $`P_{\le N^4}Z`$ and β have frequencies $`\le2N^4`$; so $`\sup_I|\cdot|^2\le CN^4\|\cdot\|^2_{L^2(I_*)}`$ (with tails), and $`\int_{I_0}\int_B\varpi_Q(|P_{\le N^4}Z|^2+|\beta p|^2)\le N^{-C_0+C}`$, where (d1), (d2), (d4) were used. The remaining part $`𝖮P_{>N^4}Z`$ of z contributes $`\le CN^{-7}`$. So for C<sub>0</sub> large (3.10) remains true with $`\frac c2`$ and with B<sup>c</sup> as the domain of integration, and there $`|𝖠|\ge(2c_qN^{-(2q-3)C_0}-C\Lambda_6^{-1}𝔩^p)|b|`$. The upper bound follows from $`|𝖠|\le𝔩^C(|z|+|\beta|)`$, (d2) and (d4). □

---

## 4. Reduction to a Gaussian estimate

### 4.1. Hidden variables
Let $`T\ll C_1\ll C_*`$ be large constants depending on T, $`h_*=\pi/(C_*M)`$, $`h_1=\pi/(C_1M)`$, $`\chi_0\in C_c^\infty(ℝ)`$, $`\chi_0=1`$ on $`[-1,1]`$, $`\mathrm{supp}\,\chi_0\subset[-\frac32,\frac32]`$, and for a block Q
```math
\phi_k(x)=(2C_*M)^{-\frac12}\chi_0\Big(\frac{x-x_Q}{C_*M}\Big)e^{ikx},\qquad𝒦_1=\{k\in h_1ℤ:|k-6M|\le\tfrac W{100}\},\quad𝒦_3=\{k\in h_*ℤ:|k-3M|\le W\},
```
and let $`\phi_k^{(1)}`$ be defined in the same way with C<sub>1</sub> in place of C<sub>\*</sub>.
Let $`g^1\inℂ^{𝒦_1}`$, $`g^3\inℂ^{𝒦_3}`$ be vectors of independent standard complex Gaussian variables ($`𝔼|g|^2=2`$), γ their law, and
```math
G_1=\kappa M^{-1}\sum_{k\in𝒦_1}g^1_k\phi^{(1)}_k,\qquad G_3=\kappa\delta M^{-1}\sum_{k\in𝒦_3}g^3_k\phi_k.\qquad(4.1)
```
The functions $`\phi_k,\phi_k^{(1)}`$ have rapidly decreasing Fourier transforms around k on the scale $`M^{-1}`$, and $`\sum_k|\langle\phi_k,f\rangle|^2\le C\|f\|^2`$. So for a small constant $`\kappa=\kappa(C_*)`$ the covariances satisfy $`\mathrm{Cov}(G_1)+\mathrm{Cov}(G_3)\le\frac12𝒞`$, and under the Gaussian measure g<sub>L</sub> we can write $`\varphi=\rho+G_1+G_3`$ with independent $`\rho,g^1,g^3`$. We take the density $`𝒵^{-1}e^{-𝒱(\rho+G_1+G_3)}`$ with respect to $`\mathrm{Law}(\rho)\otimes\gamma`$; then $`\varphi=\rho+G_1+G_3`$ has the law $`\mu_{\theta,L}`$. The function $`𝒱(\rho+G_1+G_3)`$ is even and convex, so linear functionals of $`(\rho,g^1,g^3)`$ have moments not larger than the Gaussian ones. As $`\sum_k|S(s)\phi_k(x)|^2\le CW`$ for all s (there are $`\le CMW`$ indices, and $`|S(s)\phi_k|\le CM^{-1/2}`$, because the ℓ<sup>1</sup> norm of the Fourier coefficients does not change), with probability $`\ge1-C_B\theta^{-B}`$
```math
\sup_{|s|\le\theta,\,x}|S(s)G_1|\le a\,𝔩,\qquad\sup_{|s|\le\theta,\,x}|S(s)G_3|\le\delta a\,𝔩,\qquad|g^1_k|,|g^3_k|\le𝔩 .\qquad(4.2)
```

Let 𝔉 be the set of all φ for which the trajectory with $`u(0)=\varphi`$ is typical and (N\*) fails. For $`\varphi\in𝔉`$ there are Z and $`(t_0,Q,\Lambda_6)`$ as in Section 3. *Every* pair $`(u,Z)`$ of a typical trajectory u and a function Z which has all the properties of Section 3 with the triple $`𝔮=(t_0,Q,\Lambda_6)`$ is called a *truth* with this triple (no choice is made). There are at most θ<sup>C</sup> possible triples. For fixed 𝔮 and ρ let $`\Xi=\Xi(𝔮,\rho)`$ be the set of all $`(g^1,g^3)`$ with (4.2) such that $`\rho+G_1+G_3`$ is the initial value of a truth with the triple 𝔮. (Only finitely many modes of u and Z enter; the sets are projections of Borel sets in Polish spaces and so they are universally measurable.)

**Lemma 4.1.** $`ℙ(𝔉)\le C_B\theta^{-B}+\theta^C\exp(CM𝔩^{p+1})\sup_{𝔮,\rho}\gamma(\Xi(𝔮,\rho))`$.

*Proof.* Fix 𝔮, ρ with Ξ ≠ ∅. If $`(g^1,g^3),(\tilde g^1,\tilde g^3)`$ satisfy (4.2) and the first point is in Ξ, then $`|\Pi(\rho+G_1+G_3)|\le𝔩`$, hence $`|\Pi(\rho+\tilde G_1+\tilde G_3)|\le4𝔩`$, and $`|𝒱(\rho+G_1+G_3)-𝒱(\rho+\tilde G_1+\tilde G_3)|\le C𝔩^p\int|\Pi(G_1+G_3-\tilde G_1-\tilde G_3)|dx+1\le CM𝔩^{p+1}`$ (the first, quadratic term of 𝒱 sees only the tails of $`\hat\phi_k`$ at frequencies $`\ge\theta/2`$, and $`\|\rho\|\le2\theta`$). So the conditional law of $`(g^1,g^3)`$ given ρ gives the mass $`\le2\exp(CM𝔩^{p+1})\gamma(\Xi)`$ to Ξ; the denominator is estimated from below by the integral over the set (4.2), whose measure γ is $`\ge\frac12`$. □

### 4.2. The net and the decoupling
Fix 𝔮, ρ. *Cells:* we cover the set of all truths with $`(g^1,g^3)\in\Xi`$ by cells 𝔫 such that for two truths $`(u,Z),(\tilde u,\tilde Z)`$ in one cell
```math
|𝖮(u-\tilde u)(𝗍_j,x)|+|𝖮(Z-\tilde Z)(𝗍_j,x)|\le M^{-200}\qquad(|x-x_Q|\le\Lambda,\ 0\le j\le J_1).\qquad(4.3)
```
The functions $`\chi_{2\Lambda}𝖮u(𝗍_j)`$, $`\chi_{2\Lambda}𝖮Z(𝗍_j)`$ are bounded by M<sup>C</sup> ((3.8)) and have frequencies $`\le3n_1`$ up to $`M^{-B}`$; so each of them is described with this accuracy by $`\le C\Lambda n_1`$ Fourier coefficients. Hence the number of cells is at most
```math
\exp(CJ_1\Lambda n_1\log M)\le\exp(\Lambda n_1^{8})=\exp(M^{2-c_1+8b}).\qquad(4.4)
```
Let $`𝖤_{𝔫}`$ be the set of all $`(g^1,g^3)\in\Xi`$ which belong to a truth in the cell 𝔫. By the Cauchy-Schwarz inequality
```math
\gamma(𝖤_{𝔫})^2\le(\gamma\otimes\gamma\otimes\gamma)\{(g^1_0,g^1_1,g^3):\ (g^1_0,g^3)\in𝖤_{𝔫},\ (g^1_1,g^3)\in𝖤_{𝔫}\}.\qquad(4.5)
```

**Proposition 4.2.** *For every cell 𝔫 there is a set $`𝒢_{𝔫}`$ of pairs $`(g_0^1,g^1_1)`$ with $`\gamma\otimes\gamma(𝒢^c_{𝔫})\le\exp(-MWM^{-Cc''})`$ such that for $`(g_0^1,g_1^1)\in𝒢_{𝔫}`$ the set $`𝒞=\{g^3:(g^1_0,g^3),(g^1_1,g^3)\in𝖤_{𝔫}\}`$ satisfies $`\gamma(𝒞)\le\exp(-MWM^{-Cc''})`$.*

*Theorem 2 follows:* by (4.4), (4.5) $`\gamma(\Xi)\le\exp(M^{2-c_1+8b}-\frac13M^{2-c-Cc''})\leq \exp(-M^{2-2c})`$, because $`2c<c_1-8b`$. As $`M^{2-2c}\ge CM𝔩^{p+1}+M`$ and $`M\ge\exp(\frac12(\log\theta)^{1/3})\ge(\log\theta)^2`$, Lemma 4.1 gives $`ℙ(𝔉)\le C_B\theta^{-B}`$, and the trajectory is typical with probability $`\ge1-2\theta^{-1/2}`$. □

The rest of the text is the proof of Proposition 4.2. We fix $`𝔮,\rho,𝔫`$ and $`(g^1_0,g^1_1)`$, suppose $`𝒞\ne\emptyset`$ and fix a point $`g^3_*\in𝒞`$ and truths $`(u_*^{(\nu)},Z_*^{(\nu)})`$, $`\nu=0,1`$, in the cell 𝔫 with the data $`\varphi_*^{(\nu)}=\rho+G_1[g^1_\nu]+G_3[g^3_*]`$. A *representative* truth $`(u_{𝔫},Z_{𝔫})`$ of the cell is chosen once for all, independently of $`(g^1_0,g^1_1)`$. We put
```math
e_1=G_1[g^1_1]-G_1[g^1_0],\qquad v_2(t)=S(t)P_{I_2}\rho,\qquad I_2=\{|k+2M|\le10W\}.\qquad(4.6)
```
v<sub>2</sub> does not depend on $`g^1,g^3`$ (up to $`M^{-B}`$ it is the I<sub>2</sub>-part of the free evolution of φ); $`|S(t)e_1|\le2a𝔩`$, $`|v_2|\le5a𝔩`$ by (T1) and (4.2).

---

## 5. The model

Let $`\nu\in\{0,1\}`$ be fixed in this section and drop the index (ν).

### 5.1. Definition
For $`e\inℰ_3=\mathrm{span}_{ℂ}\{\phi_k:k\in𝒦_3\}`$ let $`v=v[e]`$ be the solution of
```math
v=S(t)e+𝖦\big[𝒩^\flat(u_*+v)-𝒩^\flat(u_*)\big],\qquad\bar{𝗎}=\bar{𝗎}[e]=u_*+v.\qquad(5.1)
```
For $`\psi\inℰ_7=\mathrm{span}\{\phi_k:k\in h_*ℤ,|k-7M|\le2W\}`$ let $`\zeta_\psi=\zeta_\psi[e]`$ be the solution of $`\zeta=S(t)\psi+𝖦A^\flat_{\bar{𝗎}}\zeta`$. With $`z_{*,j}=𝖮Z_*(𝗍_j)`$ and $`𝖲z_*(s)=S(s-𝗍_j)z_{*,j}`$ for $`𝗍_{j-1}\le s<𝗍_j`$ we define the real numbers
```math
𝖯_\psi(e)=-\langle\!\langle𝖲z_*,A^\flat_{\bar{𝗎}}\zeta_\psi\rangle\!\rangle.\qquad(5.2)
```
So $`𝖯_\psi(e)`$ is computed from u<sub>\*</sub>, from the *low* modes of Z<sub>\*</sub> at the times $`𝗍_j`$, and from e.

**Lemma 5.1.** *Let $`h(k)=\max(1,(k/M)^{1/2})`$ and $`\|F\|_{𝒳_h}=\sum_kh(k)\|P_kF_{\rm hi}\|_X+n_1\|F_L\|_{L^\infty L^2}`$, $`r_B=M^{-\frac12+2c_3}`$. For $`\|e\|\le r_B`$ (also for complexified e, see the proof) (5.1) has a unique small solution with $`\|v\|_{𝒳_h}\le3Cr_B`$; the operators $`𝖦A^\flat_{\bar{𝗎}},𝖦^*A^\flat_{\bar{𝗎}}`$ have norms $`\le n_1^{-1/5}`$ on $`𝒳_h`$; and $`v,\zeta_\psi,𝖯_\psi`$ are analytic functions of the real coordinates of e in this ball, with $`\|\zeta_\psi\|_{𝒳_h}\le C\|\psi\|`$, $`|𝖯_\psi|\le M^C\|\psi\|`$.*

*Proof.* To complexify, replace $`(v,\bar v)`$, $`(\zeta,\bar\zeta)`$ by independent pairs $`(v,v^\natural),\dots`$ which satisfy the equation and its formal conjugate; all estimates below are multilinear and do not use that $`v^\natural=\bar v`$. For the part of the potential which contains only u<sub>\*</sub> we have Lemma 2.2; the transitions $`k\to k'\ge8k`$, $`k'\geq M`$, cost $`h(k')h(k)^{-1}(kk')^{-1/2}\le M^{-1/2}`$ if k ≤ M and $`k^{-1}`$ if k ≥ M, and those with $`k'\sim k`$ cost $`k^{-1/4}`$. The other terms are $`P^\flat[R(u_*)v^{(\pm)}\cdots v^{(\pm)}F^{(\pm)}]`$ with n ≥ 1 factors v. For $`\|v\|_{𝒳_h}\le3Cr_B`$ we have $`\sup|v|\le C\sum_kk^{1/2}\|v_k\|_X+n_1^{1/2}\|v_L\|_{L^\infty L^2}\lesssim_+M^{1/2}r_B=M^{2c_3}`$. If the output frequency is $`k'\ge M`$, one of the factors has a frequency $`\ge k'/(8p)`$: if it is a wave of u<sub>\*</sub>, it has the amplitude $`\lesssim_+k'^{-1/2}`$; if it is v or F, its norm in X has the factor $`h(k')^{-1}`$. We estimate two of the factors v, F in $`L^4_{tx}`$ (among them the one with the high frequency, if it is v or F; a factor F<sub>L</sub> or v<sub>L</sub> is estimated by its sup norm $`\le n_1^{1/2}\|F_L\|_{L^\infty L^2}`$ and the other factor in L<sup>2</sup>) and the others by their sup norms, and get $`\|P_{k'}[\dots]\|_{X'}\le C\|P_{k'}[\dots]\|_{L^2_{tx}}\lesssim_+h(k')^{-1}r_BM^{2c_3(p-2)}\|F\|_{𝒳_h}`$. As $`c_3=\frac1{100p}`$, this is $`\le M^{-2/5}h(k')^{-1}\|F\|_{𝒳_h}`$. For the slaved part (2.6) gives an additional $`n_1^{-3}`$. So the right side of (5.1) is a contraction, etc. The bound of $`𝖯_\psi`$ is crude; by 2.5 and the Neumann series ζ<sub>ψ</sub> lives in $`|x-x_Q|\le C\Lambda_6M^{c''}`$ up to $`M^{-B}`$ (see 5.2), and there $`\|𝖲z_*\|\le M^C`$. □

### 5.2. Finite speed
All waves in (5.1) and in the equation of ζ<sub>ψ</sub> have frequencies $`\le2\Lambda_6`$ (up to the tails of $`\hat\phi_k`$). The Neumann series of $`(1-𝖦A^\flat_{\bar{𝗎}})^{-1}`$ can be cut off after $`n_B=C(B)/b`$ terms with an error $`M^{-B}`$, and by (2.9) each application of $`𝖦A^\flat`$ enlarges the region where a wave with frequencies ≤ λ lives by $`C\lambda M^{c''}`$. As $`\Lambda_6M^{2c''}\ll\Lambda`$, *v, ζ<sub>ψ</sub> and all other response waves which start with $`e,e'\inℰ_3`$ or $`\psi\inℰ_7`$ live in $`|x-x_Q|\le\frac18\Lambda`$ up to errors $`M^{-B}(1+|x-x_Q|/\Lambda)^{-B}`$.* More precisely, in each term of the series decompose all waves dyadically: a term in which μ is the largest frequency of the response waves lives in $`|x-x_Q|\le C\max(\mu,M)M^{c''}`$. The errors $`M^{-B}`$ will not be mentioned any more.

### 5.3. Taylor polynomials
Let $`𝖯=(𝖯_{\psi_l})_l`$, where $`\psi_l=\phi_{k}`$, $`k\in h_*ℤ`$, $`|k-7M|\le2W`$, and also with $`i\phi_k`$ in place of ϕ<sub>k</sub> (real-linear functionals). For $`\|e\|\le M^{-\frac12+\frac32c_3}`$ and $`D_0=D_0(p,c_3)`$ large, Cauchy's estimates on the complex lines {τe} show that $`𝖯`$ and its derivative differ from the Taylor polynomial of degree D<sub>0</sub> at e = 0 and from its derivative by at most $`M^{-10}`$ (also in the Hilbert-Schmidt norm).

For $`g^3\in𝒞`$ let $`e=G_3[g^3]-G_3[g^3_*]`$. By (4.2), $`\|e\|^2\le C\delta^2M^{-2}\cdot MW𝔩^2\leq \delta^2`$, so these points lie well inside of the ball.

### 5.4. Exact identities
**Lemma 5.2.** *(a) Let $`(u',Z')`$ be a truth of the cell 𝔫 with the data $`\varphi_*+e`$. Then for $`\psi\inℰ_7`$,* $`\|\psi\|\le1`$
```math
𝖯_\psi(e)=\langle\!\langle\big(D𝒩(u')-D𝒩^\flat(\bar{𝗎})\big)Z',\zeta_\psi\rangle\!\rangle+O(M^{-30}).\qquad(5.3)
```
*(b) For $`e'\inℰ_3`$ let $`\xi_{e'}`$ be the solution of $`\xi=S(t)e'+𝖦A^\flat_{\bar{𝗎}}\xi`$, and $`𝖹=(1-𝖦^*A^\flat_{\bar{𝗎}})^{-1}𝖲z_*`$. Then $`D_{e'}𝖯_\psi(e)=-\int_0^T\int D^3F^\flat(P^\flat\bar{𝗎})[P^\flat𝖹,P^\flat\xi_{e'},P^\flat\zeta_\psi]dxdt`$ with $`F^\flat=e^{s'\Delta}F_\theta`$.*

*Proof.* (a) On $`(𝗍_{j-1},𝗍_j)`$ $`\zeta=\zeta_\psi`$ solves $`i\zeta_t+\zeta_{xx}-V_0\zeta=A^\flat_{\bar{𝗎}}\zeta`$, and from the definition of $`𝖦`$ we get $`\zeta(𝗍_j^-)-\zeta(𝗍_j^+)=𝖮h_j`$ with $`h_j=-i\int_{𝗍_{j-1}}^{𝗍_j}S(𝗍_j-s)A^\flat_{\bar{𝗎}}\zeta(s)ds`$ (for $`j=J_1`$ put $`\zeta(T^+)=\zeta(T^-)-𝖮h_{J_1}`$). As $`A_{u'}=D𝒩(u')`$ and $`A^\flat_{\bar{𝗎}}`$ are symmetric, $`\frac d{dt}\langle iZ',\zeta\rangle=\langle(A_{u'}-A^\flat_{\bar{𝗎}})Z'+r',\zeta\rangle`$. Summation over the intervals gives, with $`Z'(T)=0`$,
```math
-\langle iZ'(0),\psi\rangle+\sum_{j=1}^{J_1}\langle iZ'(𝗍_j),𝖮h_j\rangle=\langle\!\langle(A_{u'}-A^\flat_{\bar{𝗎}})Z',\zeta\rangle\!\rangle+\langle\!\langle r',\zeta\rangle\!\rangle .
```
$`Z'(0)`$ and r′ are small by (d7). $`\langle iZ'(𝗍_j),𝖮h_j\rangle=\langle i𝖮Z'(𝗍_j),h_j\rangle`$, by (4.3) $`𝖮Z'(𝗍_j)`$ can be replaced by $`z_{*,j}`$ in $`|x-x_Q|\le\Lambda`$, and h<sub>j</sub> is negligible outside. Finally $`\langle iz_{*,j},h_j\rangle=-\int_{𝗍_{j-1}}^{𝗍_j}\langle S(s-𝗍_j)z_{*,j},A^\flat_{\bar{𝗎}}\zeta\rangle ds`$. (b) $`𝖯_\psi=-\langle\!\langle𝖲z_*,A(1-𝖦A)^{-1}S\psi\rangle\!\rangle`$ with $`A=A^\flat_{\bar{𝗎}}`$. The derivative of $`A(1-𝖦A)^{-1}=(1-A𝖦)^{-1}A`$ is $`(1-A𝖦)^{-1}\dot A(1-𝖦A)^{-1}`$, the adjoint of $`(1-A𝖦)^{-1}`$ is $`(1-𝖦^*A)^{-1}`$, $`\dot A=D^2𝒩^\flat(\bar{𝗎})[\xi_{e'},\cdot]`$, since $`D_{e'}\bar{𝗎}=\xi_{e'}`$ by (5.1), and $`\langle D^2𝒩^\flat(w)[a,b],c\rangle=\int D^3F^\flat(P^\flat w)[P^\flat a,P^\flat b,P^\flat c]dx`$. □

A truth satisfies the corresponding equation: $`Z'=𝖦^*[A_{u'}Z']+𝖲z'+O(M^{-30})`$ on $`|x-x_Q|\le\Lambda`$, for the part with frequencies $`\le M^3`$ (only this part is used), $`z'_j=𝖮Z'(𝗍_j)`$. (5.4)
Indeed $`𝖣^*`$ is the backward Duhamel operator with the value 0 at T, and $`𝖪^*`$ the one with the value 0 at the next time $`𝗍_j`$; the low part of Z′ on $`(𝗍_{j-1},𝗍_j)`$ is $`S(s-𝗍_j)𝖮Z'(𝗍_j)`$ plus $`𝖪^*[A_{u'}Z']`$. In the same way
```math
u'-u_*=S(t)e+𝖦[𝒩(u')-𝒩(u_*)]+O(M^{-100})\quad\text{on }|x-x_Q|\le\Lambda-C\mu M^{c''}\ \text{ for the frequencies }\le\mu.\qquad(5.5)
```

---

## 6. The model at the points of 𝒞

In this section ν is fixed, $`g^3\in𝒞`$, $`e=G_3[g^3]-G_3[g^3_*]`$, $`(u',Z')`$ is a truth of the cell 𝔫 with the data $`\varphi_*+e`$, $`\bar{𝗎}=u_*+v[e]`$. Let $`w=P^\flat u'`$, $`h=(\Pi-P^\flat)u'`$. The number s′ in the definition of f<sup>♭</sup> is
```math
s'=\tfrac14\,𝔼_{\mu_{\theta,L}}|(\Pi-P^\flat)\varphi(0)|^2\in[0,C\Lambda_6^{-1}].\qquad(6.1)
```

**Proposition 6.1.** $`|𝖯^{(\nu)}_\psi(e)|\le M^{-3+4c_1}\|\psi\|`$ *for all $`\psi\inℰ_7`$ and all $`g^3\in𝒞`$, $`\nu=0,1`$.*

### 6.1. The functional Φ
Let $`\Phi=𝒩-𝒩^\flat`$. It is the gradient of
```math
ℋ_\Phi(u)=\int\Big[F_\theta(\Pi u)-F^\flat(P^\flat u)-\tfrac{V_0}2\big(|\Pi u|^2-|P^\flat u|^2\big)\Big]dx .
```
By Taylor's formula and $`F^\flat=F_\theta+s'\Delta F_\theta+O(s'^2)`$, $`\Delta=4\partial\bar\partial`$, $`V_\theta=2\partial\bar\partial F_\theta`$, the integrand is, up to a constant,
```math
\{DF_\theta(w)[h]-V_0\mathrm{Re}(\bar wh)\}+\tfrac12(|h|^2-4s')(V_\theta(w)-V_0)+\mathrm{Re}(h^2\partial^2F_\theta(w))+𝒪_3,\qquad(6.2)
```
where every term of $`𝒪_3`$ has three factors $`h^{(\pm)}`$ or a factor $`s'^2`$ or $`s'h^{(\pm)}`$; a factor s′ counts as two big waves in what follows.

*Big waves.* Let $`c_7=(100p)^{-2}`$, $`c_6=c_7^2/(100p)`$. A factor of a product is called *big* if its frequency is $`\ge c_6\Lambda_6`$. Consider a product of waves of total frequency zero with exactly two big factors, one of them conjugated and one not, with frequencies k, l, and let $`|k-l|\sim j_0\geq \Lambda_6^{-1}`$. Then
```math
\text{the phase of the product is }\ge c\,j_0\Lambda_6,\ \text{ or two of the other factors have frequencies }\ge c_8(j_0\Lambda_6)^{\frac12},\qquad(6.3)
```
$`c_8=c_7c_6`$. (If all others are $`\le c_8(j_0\Lambda_6)^{1/2}`$, the first alternative holds, since $`|k^2-l^2|\ge c_6j_0\Lambda_6`$. Let only one of them, n, be larger. If $`n\le4p\,c_8(j_0\Lambda_6)^{1/2}`$, the first alternative holds for the same reason. If n is larger than this, then $`j_0\ge n/8`$, so $`j_0\ge cc_8^2\Lambda_6`$, $`n\ge c\Lambda_6`$, and the phase, computed as in the second case of Lemma 2.2, is $`\ge c\Lambda_6^2`$.) If both big factors are not conjugated (or both are) and all the others are small, the phase is $`\ge c\Lambda_6^2`$ (in every term of (6.2) one of the two is h or the corresponding part of Z′, ζ, H, so its frequency is $`\ge\Lambda_6`$, while the squares of all small ones add up to at most $`4pc_6^2\Lambda_6^2`$).
In the first alternative the gain can be combined with the bounds (T2), (T3) of the coefficient and of the pair $`|h|^2-4s'`$ by Remark 2.1a. (If a third factor has a frequency $`\ge c\Lambda_6`$, then $`j_0\ge c\Lambda_6`$, these bounds are not better than the products of the amplitudes, and Lemma 2.1 itself is enough.)
*Edge.* If one of the two big factors is h (or Z<sub>h</sub>, ζ<sub>h</sub>, a test function H<sub>h</sub>) and the other one belongs to P<sup>♭</sup>, then both frequencies are in the window $`||k|-\Lambda_6|\le1+2j_0`$. By (T1) such a part of u′ has the amplitude $`\lesssim_+(1+j_0)^{1/2}\Lambda_6^{-1}`$. For such a part of Z′ we use (d6) if $`1+2j_0\le\frac14\Lambda_6`$; for larger j<sub>0</sub> (3.8) gives the same bound, because both frequencies are $`\ge c_6\Lambda_6`$ and $`(1+j_0)^{1/2}\Lambda_6^{-1}\ge c\Lambda_6^{-1/2}`$. (Both frequencies are in this window also for the pairs $`(h,H_h)`$, $`(h,\zeta_h)`$, $`(Z'_h,\zeta_h)`$, because H and ζ have only frequencies $`\le\Lambda_6+1`$. This is not true for $`(h,h)`$ and $`(h,Z'_h)`$; these pairs are treated separately.)

### 6.2. The difference $`s=P^\flat(u'-\bar{𝗎})`$
Let $`R_\lambda=\max(\lambda,M)M^{2c''}`$, $`\chi_{x_0,R}(x)=\chi((x-x_0)/R)`$ and for states with frequencies $`\le2\Lambda_6`$
```math
\|F\|_{\rm loc}=\sup_{x_0}\Big(1+\frac{|x_0-x_Q|}{\Lambda_6M^{3c''}}\Big)^{-B}\Big[\sum_\lambda R_\lambda^{-\frac12}\|\chi_{x_0,R_\lambda}P_\lambda F_{\rm hi}\|_X+n_1M^{-\frac12}\|\chi_{x_0,R_M}F_L\|_{L^\infty L^2}\Big]
```
with B so large that the first factor is $`\le M^{-100}`$ for $`|x_0-x_Q|\ge\Lambda/4`$.

**Lemma 6.2.** $`\|s\|_{\rm loc}\lesssim_+\Lambda_6^{-3/2}`$. *In particular, for every $`C=C(p)`$ and $`R_\lambda\le R\le\Lambda_6M^{Cc''}`$: $`\|\chi_{x_Q,R}s_\lambda\|_X\lesssim_+R^{\frac12}\Lambda_6^{-\frac32}`$, $`\|\chi_{x_Q,R}s_L\|_{L^\infty L^2}\lesssim_+R^{\frac12}\Lambda_6^{-\frac32}n_1^{-1}`$; and $`|s|\lesssim_+\Lambda_6^{-1/2}`$ for $`|x-x_Q|\le\Lambda_6M^{Cc''}`$.* (The number B depends only on c<sub>1</sub>, so the weight is $`\ge M^{-C'c''}`$ in this region. Outside of it, for $`|x-x_Q|\le\frac12\Lambda`$, the response waves are $`O(M^{-B'})`$ for every B′ by 5.2, and $`|s|\le M^C`$; so this part does not matter in 6.3, 6.4 and in Section 7.)

*Proof.* Let $`𝒩_0^\flat(w)=P^\flat[f^\flat(w)-V_0w]`$. By (5.1) and (5.5), in $`|x-x_Q|\le\frac12\Lambda`$ and up to $`O(M^{-100})`$,
```math
s=P^\flat𝖦\big[𝒩_0^\flat(w)-𝒩_0^\flat(w-s)\big]+P^\flat𝖦\big[\Phi(u')-\Phi(u_*)\big].\qquad(6.4)
```
*(a) The linear part:* $`𝒩^\flat_0(w)-𝒩_0^\flat(w-s)=D𝒩_0^\flat(w)s+(\text{terms with}\ge2\text{ factors }s)`$. *$`F\mapsto𝖦D𝒩_0^\flat(w)F`$ has a norm $`\lesssim_+n_1^{-1/4}`$ for $`\|\cdot\|_{\rm loc}`$.* For a transition $`\lambda\to\lambda'`$ with $`R_{\lambda'}\ge R_\lambda`$ we cover the interval of radius $`2R_{\lambda'}`$ by $`CR_{\lambda'}/R_\lambda`$ intervals of radius R<sub>λ</sub>; by orthogonality $`\|\chi_{x_0,2R_{\lambda'}}F_\lambda\|_X\lesssim(R_{\lambda'}/R_\lambda)^{\frac12}\sup_{x_1}\|\chi_{x_1,R_\lambda}F_\lambda\|_X`$, and (2.5) can be used without a loss. If $`R_{\lambda'}<R_\lambda`$ then λ ≥ M, the output in the ball of radius $`R_{\lambda'}`$ needs only $`\chi_{x_0,2R_\lambda}F_\lambda`$ and we lose $`(R_\lambda/R_{\lambda'})^{\frac12}\le(\lambda/M)^{\frac12}`$ in (2.5), which leaves $`(\lambda\lambda')^{-\frac12}(\lambda/M)^{\frac12}\leq M^{-1/2}`$ (for $`\lambda'\ll\lambda`$). The low modes are treated in the same way with (2.6).
*(b) The source.* We show $`\|\chi_{x_0,R}𝖦P_\lambda P^\flat\Phi(u')\|_X\lesssim_+R^{\frac12}\Lambda_6^{-\frac32}`$ for $`R\ge R_\lambda`$ (and for u<sub>\*</sub>). Let H ∈ X, $`\|H\|_X\le1`$, with frequencies ∼ λ in the ball $`|x-x_0|\le2R`$. We have to estimate $`\int_0^T Dℋ_\Phi(u')[H]dt`$. We apply Lemma 2.1 with $`F=\chi_{x_0,4R}`$, $`\|F\|_X\le CR^{\frac12}`$. In (6.2) with one factor replaced by H there are the following products.
 *H is not big.* Then there are at least two big waves of u′. Three or more: the amplitude is $`\lesssim_+\Lambda_6^{-\frac32}`$. Two, both (un)conjugated: amplitude $`\lesssim_+\Lambda_6^{-1}`$, gain $`\Lambda_6^{-1}`$. A pair $`h\bar w_l`$ or $`\bar hw_l`$ with difference $`\sim j_0`$: the amplitude is $`\lesssim_+(1+j_0)\Lambda_6^{-2}`$; for $`j_0\ge1`$ there is by (6.3) a gain $`(j_0\Lambda_6)^{-\frac12}`$ or a further wave of u′ (besides H) of size $`\lesssim_+(j_0\Lambda_6)^{-\frac14}`$; the result is $`\lesssim_+\Lambda_6^{-\frac32}`$. The pair $`|h|^2-4s'`$ at frequencies $`\sim j_0`$ (or $`\le\Lambda_6^{-1}`$): by (T3) and (6.1) the amplitude is $`\lesssim_+\Lambda_6^{-\frac32}(j_0+L^{-1})^{\frac12}`$, and for $`j_0\ge1`$ the same gain gives $`\lesssim_+\Lambda_6^{-\frac32}j_0^{\frac12}(j_0\Lambda_6)^{-\frac14}\le\Lambda_6^{-\frac32}`$.
 *H is big.* If there are three big waves of u′ we are done. Two: if $`\sigma_1k+\sigma_2l=\pm n+r`$, where n is the frequency of H and r the sum of the others, then the phase is $`\ge c\Lambda_6^2`$ or one of the other waves has a frequency $`\ge c\Lambda_6`$, which is as good as a third big wave. [If the three big factors are all of the same type, the squares add up. Otherwise let $`N_1,N_2`$ be the frequencies of the two factors of the same type and $`N_3=N_1+N_2+r`$ that of the third one; $`N_1^2+N_2^2-N_3^2=-2N_1N_2-2(N_1+N_2)r-r^2`$, and $`|N_1N_2|\ge c\Lambda_6\max_i|N_i|`$, which is larger than the terms with r if all other waves are $`\le c\Lambda_6`$ with a small constant c.] So we get $`\lesssim_+\Lambda_6^{-1}\Lambda_6^{-1}`$, or three big waves. One, and this wave and H are both conjugated or both not conjugated in the product: gain $`\Lambda_6^{-1}`$, amplitude $`\Lambda_6^{-\frac12}`$. One, and exactly one of the two is conjugated: both are in the edge window. The coefficient is (a part of) $`V_\theta-V_0`$, and we need its part with frequencies $`\sim j_0`$. For $`j_0\le\Lambda_6^{-1}`$: $`\lesssim_+\Lambda_6^{-1}\cdot\Lambda_6^{-\frac12}`$ by (T1), (T2), and because the mean of $`V_\theta(w)`$ differs from V<sub>0</sub> by at most $`C\Lambda_6^{-\frac12}`$ (see the proof of Lemma 2.2). For $`j_0\ge\Lambda_6^{-1}`$ in the first alternative of (6.3): the coefficient is $`\lesssim_+\min(j_0^{\frac12},j_0^{-\frac12})`$, and we get $`\lesssim_+(1+j_0)^{\frac12}\Lambda_6^{-1}\min(j_0^{\frac12},j_0^{-\frac12})(j_0\Lambda_6)^{-\frac12}\lesssim\Lambda_6^{-\frac32}`$. [For $`j_0\le1`$ we use Remark 2.1a (i) with $`𝖻=Cj_0^{\frac12}𝔩`$ and $`\Omega=cj_0\Lambda_6`$. The part of the coefficient with time frequencies ≤ cΩ is $`\le C𝖻`$, and the other factors give the gain $`\Omega^{-\frac12}`$; the rest of the coefficient is $`\le C\Omega^{-1}𝖻`$. Both contributions are $`\lesssim_+\Omega^{-\frac12}𝖻\lesssim_+\Lambda_6^{-\frac12}`$, times the amplitude $`\Lambda_6^{-1}`$ of the edge wave. The factor $`𝖻`$ in the second one is needed: the bound $`\Omega^{-1}`$, which follows from (1.1) alone, is not enough for $`j_0<\Lambda_6^{-\frac12}`$.] In the second alternative the coefficient has two waves $`\ge g=c_8(j_0\Lambda_6)^{\frac12}`$: by the second part of (T2) (two factors with frequencies ≥ g) it is $`\lesssim_+\min(j_0,1)^{\frac12}(j_0\Lambda_6)^{-\frac12}`$, and we get again $`\lesssim_+\Lambda_6^{-\frac32}`$.
 For the slaved part $`s_L=𝖪[\dots]`$ we use the free waves $`H=S(\cdot-t)\eta`$ on $`[𝗍_j,t]`$ in Lemma 2.1 (gain $`\Omega^{-1}`$); only pairs with small j<sub>0</sub> have no gain, and for these $`𝖪`$ gives the factor $`n_1^{-6}`$, and $`\Lambda_6^{-\frac32}j_0^{\frac12}`$, $`j_0\le Cn_1`$.
*(c) Conclusion.* Terms with ≥ 2 factors s: let $`\|s\|_{\rm loc}\le M^{C c''}\Lambda_6^{-\frac32}`$ on $`[0,\tau]`$. For $`|x-x_Q|\le\Lambda_6M^{3c''}`$ the weight is $`\ge2^{-B}`$, so there $`|s_\lambda|\le C\lambda^{\frac12}R_\lambda^{\frac12}\|s\|_{\rm loc}\lesssim_+\Lambda_6^{-\frac12}`$. For $`\Lambda_6M^{3c''}\le|x-x_Q|\le\frac12\Lambda`$ we have $`v=O(M^{-B'})`$ by 5.2, so $`s=P^\flat(u'-u_*)+O(M^{-B'})`$ is a difference of two typical functions whose low parts differ by at most $`n_1^{-3}`$ ((4.3), (T1), and the intervals $`[𝗍_j,𝗍_{j+1})`$ have a length $`\le n_1^{-6}`$), and $`|s|\lesssim_+n_1^{-\frac12}`$ by (T1). By Lemma 2.5 $`\|\chi_{x_0,R}s_\lambda\|_{L^2_{tx}}\le M^{Cc''}R^{\frac12}\sup_{x_1}\|\chi_{x_1,R_\lambda}s_\lambda\|_XR_\lambda^{-\frac12}`$ for all R ≥ M, also if R < λ. We estimate one factor s in this way and the others by their sup norms; so these terms are $`\lesssim_+n_1^{-\frac12}\|s\|_{\rm loc}`$ (with the weight at x<sub>0</sub>). $`𝖦`$ is a Volterra operator, $`s(0)=0`$, and $`\tau\mapsto\|s\|_{\rm loc,[0,\tau]}`$ is continuous except for the times $`𝗍_j`$, where the low part of s jumps to $`O(M^{-100})`$. So the usual continuity argument gives the claim on $`[0,T]`$. □

### 6.3. Waves ζ<sub>ψ</sub> with their history
Let $`\|\psi\|\le1`$, $`\zeta=\zeta_\psi=𝖱_{\bar{𝗎}}S\psi`$. In the Neumann series we collect the terms in which μ is the largest frequency of all response waves (μ = M if it is $`\le M_+`$): $`\zeta=\sum_\mu\zeta^{(\mu)}`$. $`\zeta^{(\mu)}`$ lives in $`|x-x_Q|\le\bar R_\mu=\max(\mu,M)M^{Cc''}`$ and by Lemma 2.2, 2.3 and 5.1 [with the potential of $`\bar{𝗎}=w-s`$: the additional terms with factors s are smaller]
```math
\|P_\lambda\zeta^{(M)}\|_X\lesssim_+M^{c_5}(\lambda M)^{-\frac12}\ (\lambda\le M_-),\quad\|\zeta^{(M)}\|_X\lesssim1,\quad\|\zeta_L^{(M)}\|_{L^\infty L^2}\lesssim_+M^{-\frac12+c_5}n_1^{-2},\qquad(6.5)
```
```math
\|P_{\sim\mu}\zeta^{(\mu)}\|_X\lesssim_+(\mu M)^{-\frac12+c_5},\quad\|P_\lambda\zeta^{(\mu)}\|_X\lesssim_+(\mu M)^{-\frac12+c_5}(\lambda\mu)^{-\frac12}\ (\lambda\ll\mu),\quad\mu\ge M_+ .\qquad(6.6)
```
(Here λ ≪ μ means $`\lambda\le8^{-4}\mu`$, and $`P_{\sim\mu}`$ is the projection to $`8^{-4}\mu\le|k|\le2\mu`$: three transitions between neighbouring dyadic blocks cost only $`\mu^{-3/4}`$, four of them cost $`\mu^{-1}`$.)
(After the last visit to μ the sum over all paths from μ to λ is $`\lesssim_+(\lambda\mu)^{-1/2}`$; for the slaved part ζ<sub>L</sub> it is $`\lesssim_+n_1^{-3}\mu^{-1/2}`$.) *High modulations of the slaved part.* $`a(t)=S(-t)\zeta_L(t)`$ vanishes at each $`𝗍_j`$ and has on $`[𝗍_j,𝗍_{j+1})`$ the derivative $`-iS(-t)𝖮H`$, $`H=A^\flat_{\bar{𝗎}}\zeta`$. So the sum of the squares of its jumps is $`\le Cn_1^{-6}\|𝖮H\|^2_{L^2_{tx}}`$, and for $`\Omega\ge n_1^7`$ [the kernels $`\kappa_\Omega(\cdot-𝗍_j)`$ from (1.1) are then almost orthogonal, with an $`L^2_t`$ norm $`\le C\Omega^{-1/2}`$]
```math
\|Q_{>\Omega}\zeta_L\|_{L^2_{tx}}\le C\big(\Omega^{-1}+\Omega^{-\frac12}n_1^{-3}\big)\|𝖮H\|_{L^2_{tx}} .
```
For $`\zeta^{(M)}`$ we have $`\|𝖮H\|_{L^2_{tx}}\lesssim_+M^{-\frac12+c_5}`$ by (6.5) and Lemma 2.2. So for $`\Omega\ge n_1^7`$ the part $`\zeta_L^{(M)}`$ behaves in Lemma 2.1 and in (2.4) like a function of X with the norm $`\lesssim_+M^{-\frac12+c_5}`$, and the gain $`\Omega^{-1/2}`$ is available for it. In 6.5 this is used with $`\Omega=cj_0\Lambda_6`$, $`j_0\ge j_*`$, and with $`\Omega=c\Lambda_6^2`$. For Z′ we have by (3.8), (3.9) on this region
```math
\|Z'_k\|_{(\bar R_\mu)}\lesssim_+(\mu/M)^{\frac12}k^{-\frac12+\kappa_0},\quad\text{hence}\quad\|Z'\|_{(\bar R_\mu)}\,\|\zeta^{(\mu)}\|_{L^2_{tx}}\lesssim_+M^{-1+3c_5}\quad(\mu\ge M_+).\qquad(6.7)
```

### 6.4. The term with s
By (5.3) $`𝖯_\psi(e)=𝖳_1+𝖳_2+O(M^{-30})`$ with $`𝖳_1=\langle\!\langle(D𝒩_0^\flat(w)-D𝒩_0^\flat(w-s))P^\flat Z',\zeta\rangle\!\rangle`$, $`𝖳_2=\int_0^TD^2ℋ_\Phi(u')[Z',\zeta]dt`$.

*Estimate of $`𝖳_1`$.* It is a sum of integrals of products $`R(w)\,s\,Z'_k\,\zeta_\lambda`$ and of products with several factors s (Z′ and ζ with or without bar). The latter are much smaller than $`\Lambda_6^{-3/2}`$: for μ = M they are $`\lesssim_+\sup|s|\,\|s\|_{L^2}\|Z'\zeta\|_{L^2}\lesssim_+\Lambda_6^{-\frac12}\cdot M^{\frac12}\Lambda_6^{-\frac32}\cdot1`$ by Lemma 6.2, Lemma 2.5 and (3.8), and for $`\mu\ge M_+`$ they are $`\lesssim_+(\sup|s|)^2M^{-1+3c_5}\lesssim_+\Lambda_6^{-1}M^{-1+3c_5}\lesssim\Lambda_6^{-\frac32}M^{-c_1+3c_5}`$ by (6.7). Let first μ = M and $`\lambda\in[M_-,M_+]`$. One of the other factors has a frequency $`\ge cM_-`$.
 (1) A wave of w: $`\lesssim_+M^{-\frac12}\|s\|_{L^4}\|\zeta\|_{L^4}\|Z'\|_{L^2}\lesssim_+\Lambda_6^{-\frac32}`$, the norms being taken on $`|x-x_Q|\le\bar R_M`$ (for s<sub>L</sub> take the sup norm of s<sub>L</sub> and $`\|\zeta\|_{L^2}`$; s<sub>κ</sub> with $`\kappa\ge M_+`$ comes with a wave of w with a frequency ≥ cκ, and then we use $`\|s_\kappa\|_{L^2}\lesssim_+M^{\frac12}\Lambda_6^{-\frac32}`$ on this region and $`\|Z'\zeta\|_{L^2}\lesssim_+1`$; or it comes with $`Z'_k`$, $`k\ge c\kappa`$, and then $`\|Z'_k\|_{L^2}\|s_\kappa\zeta\|_{L^2}\lesssim_+\kappa^{-\frac12}\cdot\kappa^{-\frac12}\|s_\kappa\|_X\lesssim_+\kappa^{-\frac12}\Lambda_6^{-\frac32}`$ by (2.2) (for $`\kappa\le16M_+`$, where (2.2) can not be used, $`\|Z'_k\|_{L^2}\|s_\kappa\|_{L^4}\|\zeta\|_{L^4}\lesssim_+M^{-\frac12}\cdot M^{\frac12}\Lambda_6^{-\frac32}`$)).
 (2) $`Z'_k`$, $`k\ge cM_-`$: $`\|Z'_k\|_{L^2}\|s\|_{L^4}\|\zeta\|_{L^4}\lesssim_+M^{-\frac12}M^{\frac12}\Lambda_6^{-\frac32}`$.
 (3) Only s<sub>κ</sub>: $`\|s_\kappa\|_{L^2}\|P_{\le cM_-}Z'\,\zeta\|_{L^2}\lesssim_+M^{\frac12}\Lambda_6^{-\frac32}\cdot M^{-\frac12}`$ by (2.2) and (3.8).
 For $`\lambda\le M_-`$ and for ζ<sub>L</sub> the smallness of ζ in (6.5) replaces the big wave: $`\lesssim_+\Lambda_6^{-\frac32}M^{c_5}`$. For $`\mu\ge M_+`$: if κ ≫ μ, there is another factor (a wave of w or $`Z'_k`$) with a frequency ≥ cκ, which gives the factor $`\kappa^{-\frac12}`$; with $`\sup|s_\kappa|\lesssim_+\kappa\Lambda_6^{-\frac32}`$ and (6.7) we get $`\lesssim_+\kappa^{\frac12}\Lambda_6^{-\frac32}M^{-1+3c_5}\lesssim_+\Lambda_6^{-\frac32}M^{-c_1+3c_5}`$. For κ ≲ μ we have $`\|s_\kappa\|_{L^4}\lesssim_+\mu^{\frac12}\Lambda_6^{-\frac32}`$. If λ ≪ μ, then by (6.6) $`\|s\|_{L^4}\|\zeta\|_{L^4}\|Z'\|_{L^2}\lesssim_+\mu^{\frac12}\Lambda_6^{-\frac32}(\mu M)^{-\frac12+c_5}\mu^{-\frac12}(\mu/M)^{\frac12}\le\Lambda_6^{-\frac32}`$. If λ ∼ μ, there is another factor ≥ cμ, which gives $`\mu^{-\frac12}`$ as in (1), (2), (3), and the result is the same. So $`|𝖳_1|\lesssim_+\Lambda_6^{-\frac32}M^{3c_5}\le M^{-3+3c_1+Cc_5}`$.

### 6.5. The term with Φ
$`𝖳_2`$ is obtained from (6.2) by replacing two factors by Z′ and ζ. All products have at least two big factors.

*(A) At least three big factors.* Three waves of u′: $`\Lambda_6^{-\frac32}\|Z'\|\,\|\zeta^{(\mu)}\|\lesssim_+\Lambda_6^{-\frac32}`$. Two waves of u′ and $`Z'_k`$: $`\lesssim_+\Lambda_6^{-1}\Lambda_6^{-\frac12}`$. If ζ<sub>λ</sub> is one of them, then $`\mu\sim\Lambda_6`$, and with two waves of u′ or one wave of u′ and $`Z'_k`$ we get $`\lesssim_+\Lambda_6^{-1}M^{-1+3c_5}`$ by (6.7).
*(B) ζ<sub>λ</sub> and one wave of u′ are big, the others not.* If both are conjugated or both are not conjugated in the product, the phase is $`\geq c\Lambda_6^2`$ and we get the factors $`\Lambda_6^{-\frac12}`$ (wave), $`M^{-1+3c_5}`$ ((6.7)), and $`\Lambda_6^{-1}`$ (gain; for Z′ use (3.9)). Otherwise both are in the edge window of size $`1+j_0`$; the wave has the amplitude $`\lesssim_+(1+j_0)^{\frac12}\Lambda_6^{-1}`$, and among the other factors (Z′ included) there is one with a frequency $`\ge cj_0`$, which gives $`(1+j_0)^{-\frac12}`$. Together $`\lesssim_+\Lambda_6^{-1}M^{-1+3c_5}`$.
*(C) ζ<sub>λ</sub> and $`Z'_k`$ are big, the others not.* If they are not conjugated to each other: gain $`\Lambda_6^{-1}`$, and $`\Lambda_6^{-\frac12}M^{-1+3c_5}`$. Otherwise the coefficient is a part of $`V_\theta(w)-V_0`$ [the term $`-V_0\mathrm{Re}(Z'_h\bar\zeta_h)`$ etc. of (6.2) belongs to it], both are in the edge window, and by (d6) $`\|Z'_{\rm edge}\|_{(\bar R_\mu)}\lesssim_+(\Lambda_6/M)^{\frac12}(1+j_0)^{\frac12}\Lambda_6^{-1}`$. With $`\|\zeta_\lambda\|\lesssim_+(\Lambda_6M)^{-\frac12+c_5}`$ the factor of both is $`\lesssim_+(1+j_0)^{\frac12}\Lambda_6^{-1}M^{-1+3c_5}`$, and the coefficient is $`\lesssim_+(1+j_0)^{-\frac12}`$.
*(D) Two waves of u′ are big, the others not.* Both (un)conjugated: $`\lesssim_+\Lambda_6^{-1}\cdot\Lambda_6^{-1}`$. For a pair $`h\bar w_l`$ the amplitude is $`\lesssim_+(1+j_0)\Lambda_6^{-2}`$, for the pair $`|h|^2-4s'`$ it is $`\lesssim_+\Lambda_6^{-\frac32}\min(j_0+L^{-1},\Lambda_6)^{\frac12}`$. For $`\mu\ge M_+`$ (6.7) gives the factor $`M^{-1+3c_5}`$, which is enough. Let μ = M. If $`j_0\le M_-/10`$, there is another factor with a frequency $`\ge cM_-`$, or ζ<sub>λ</sub> with $`\lambda\le M_-`$; this gives the factor $`M^{-\frac12+Cc_5}`$, and we get $`\lesssim_+M^{-\frac12+Cc_5}(M\Lambda_6^{-2}+\Lambda_6^{-\frac32}M^{\frac12})\leq \Lambda_6^{-\frac32}M^{Cc_5}`$. If $`j_0\ge M_-/10`$, (6.3) gives a gain $`(j_0\Lambda_6)^{-\frac12}`$, or two more waves with together this factor (they are waves of u′ or Z′, since $`\lambda\le M_+\ll(j_0\Lambda_6)^{\frac12}`$), and we get $`\lesssim_+\Lambda_6^{-2}`$.
*(E) A wave of u′ and $`Z'_k`$ are big, the others not.* Not conjugated to each other: $`\Lambda_6^{-1}\cdot\Lambda_6^{-1}`$. A pair $`h\bar Z'_l,\bar hZ'_l,w_l\bar Z'_h,\bar w_lZ'_h`$ with an edge: by (d6) this is $`\lesssim_+(1+j_0)\Lambda_6^{-2}`$ in L<sup>2</sup> and we argue as in (D). It remains the pair $`h,Z'_h`$. By (6.2) it appears only in the combination $`𝖤_{Z'}=2\mathrm{Re}(\bar hZ'_h)`$, multiplied by $`\frac12D_{\zeta}V_\theta(w)`$, $`\zeta=P^\flat\zeta`$. For $`\mu\ge M_+`$ the trivial bound is $`\Lambda_6^{-1}M^{-1+3c_5}`$. Let μ = M. *Frequencies $`\le j_*`$:* by (d5) $`\|P_{\le j_*}𝖤_{Z'}\|_{(\bar R_M)}\lesssim_+\Lambda_6^{-1}M^{-\frac12+c_1}`$, and $`\|P_{\le j_*}D_\zeta V_\theta(w)\|_{L^2}\lesssim_+M^{-\frac12+c_5}`$, because a factor ζ<sub>λ</sub> with $`\lambda\ge M_-`$ needs another wave with a frequency $`\geq cM_-`$. The product is
```math
\lesssim_+\Lambda_6^{-1}M^{-1+c_1+c_5}\le M^{-3+3c_1+Cc_5}.
```
*Frequencies $`j_0\in[j_*,M_-/10]`$:* $`\|\bar hZ'_h\|_{(\bar R_M)}\lesssim_+\Lambda_6^{-1}`$, and in the first alternative of (6.3) the other factors give $`M^{-\frac12+c_5}`$ and the gain is $`(j_0\Lambda_6)^{-\frac12}\le M^{-1-\frac{c_1}2}`$. In the second alternative the two waves are waves of u′ [$`(j_*\Lambda_6)^{1/2}=M^{1+c_1/2}\gg M_+`$, so ζ can not be one of them]; they may be the only factors which balance ζ<sub>λ</sub>, so we use only their amplitudes $`\lesssim_+(j_0\Lambda_6)^{-\frac12}`$ and get $`\lesssim_+\Lambda_6^{-1}M^{-1-\frac{c_1}2}\lesssim M^{-3+\frac32c_1}`$. *$`j_0\ge M_-/10`$:* $`\Lambda_6^{-1}(j_0\Lambda_6)^{-\frac12}\lesssim_+M^{-\frac72+3c_1}`$. (Frequencies $`k\ge M^3`$ of the pair are trivial: $`k^{-1+2\kappa_0}`$.)

Together $`|𝖳_2|\le M^{-3+3c_1+Cc_5}`$. Since $`c_5\ll c_1`$, Proposition 6.1 is proved. □

---

Next part: [`NOTE-NON-DEGENERACY-ODD-POWERS-3.md`](NOTE-NON-DEGENERACY-ODD-POWERS-3.md) (Sections 7 to 11).
