*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, audited it in a hostile way, each of them a different part: Sections 0, 1, 2 and 6 (`AUDIT-CONVERGENCE-IN-LAW-1.md`: valid with minor fixes) and Sections 3, 4 and 5 (`AUDIT-CONVERGENCE-IN-LAW-2.md`: valid with minor fixes). They found no gap and no wrong step. The findings are small: the bound (T4) was required for all times and is needed, and controlled, only at the time 0; in some proofs, above all in that of Lemma 3, a few sentences were missing; one index was wrong, some references were missing, and some sentences were too strong. The author then made 25 corrections, nearly all of them in answer to these findings; the corrected text was not audited again. Each auditor derived a critical formula of his part again in another way. There is no independent second proof. It is not refereed, and no human has checked it. For the display on GitHub many simple formulas are written as plain text here. sha256 of the audited version: df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c.*

# P165 - A conditional theorem on convergence in law for every odd power p

31 December 2026. **Status: conditional theorem.** This text alone does not prove convergence for any power p > 6. It reduces convergence *in law* of the periodic solutions, for every odd p ≥ 3, to one statement (N\*) about the linearised equation along one typical trajectory. (N\*) is not proved here. For every odd p ≥ 5 it is proved in `NOTE-NON-DEGENERACY-ODD-POWERS.md` = [N], with another choice of the number N of Section 0; Section 10 of [N] shows that the proof below works for this choice too. So for every odd p ≥ 5 the two texts together give convergence in law without a hypothesis.

---

## 0. Statement

**Conventions.** p ≥ 3 is an odd integer, $`f(z)=|z|^{p-1}z`$, $`F(z)=\frac{|z|^{p+1}}{p+1}`$, $`V=\partial_zf=\frac{p+1}2|z|^{p-1}`$, $`U=\partial_{\bar z}f=\frac{p-1}2|z|^{p-3}z^2`$, so that $`Df(z)[a]=Va+U\bar a`$. $`𝕋_L=ℝ/2\pi Lℤ`$, $`L\in2^{ℕ_0}`$, g<sub>L</sub> is the Gaussian measure with density $`\exp(-\frac12\int|\varphi_x|^2+|\varphi|^2)`$, $`d\mu_L=Z_L^{-1}e^{-\int F(\varphi)}dg_L`$, μ is the weak limit of μ<sub>L</sub>, and u<sub>L</sub> is the solution of
```math
iu_t+u_{xx}=|u|^{p-1}u\quad\text{on }𝕋_L,\qquad \mathrm{Law}(u_L(0))=\mu_L.\qquad\text{(NLS)}
```
$`\langle g,h\rangle=\mathrm{Re}\int_{𝕋_L}g\bar h\,dx`$, ‖·‖ is the norm of $`L^2(𝕋_L)`$, gradients are taken with respect to ⟨·,·⟩; $`D=-i\partial_x`$; $`e_n(x)=(2\pi L)^{-1/2}e^{inx}`$, $`n\in L^{-1}ℤ`$.

**Approximating equations.** Let $`m\in C_c^\infty(ℝ)`$ be even, 0 ≤ m ≤ 1, m = 1 on $`[-\frac12,\frac12]`$, $`\mathrm{supp}\,m\subset[-1,1]`$, with $`|\partial_x^j\check m(x)|\le C_je^{-c|x|^{1/2}}`$ for all j (such functions exist: take m in a Gevrey class of an order between 1 and 2). For θ ≥ 4 let $`\Pi_\theta=m(D/\theta)`$ and
```math
s_\theta=\frac1{4\pi}\int_{ℝ}\frac{1-m(k/\theta)^2}{1+k^2}dk,\qquad F_\theta=e^{s_\theta\Delta}F,\quad f_\theta=e^{s_\theta\Delta}f,\quad V_\theta=e^{s_\theta\Delta}V,\quad U_\theta=e^{s_\theta\Delta}U
```
(Δ is the Laplacian of $`ℂ=ℝ^2`$). So $`F_\theta(z)=𝔼F(z+\zeta)`$ with a centred complex Gaussian variable ζ, $`𝔼|\zeta|^2=4s_\theta`$; F<sub>θ</sub> is convex and even, and $`f_\theta=2\partial_{\bar z}F_\theta`$. Let $`V_0=𝔼_\mu V(\varphi(0))`$ and
```math
iu_t+u_{xx}=V_0(1-\Pi_\theta^2)u+\Pi_\theta f_\theta(\Pi_\theta u). \qquad(\mathrm S_\theta)
```
This is $`iu_t=\nabla H_\theta(u)`$ with $`H_\theta(u)=\frac12\|u_x\|^2+\frac12V_0\langle u,(1-\Pi_\theta^2)u\rangle+\int F_\theta(\Pi_\theta u)dx`$. The modes |n| > θ evolve by $`iu_t+u_{xx}=V_0u`$ and are not coupled to the others; the modes |n| ≤ θ form a finite system of ordinary differential equations with a coercive Hamiltonian. So the flow is global, and
```math
d\mu_{\theta,L}=Z^{-1}\exp\Big(-\tfrac12V_0\langle\varphi,(1-\Pi_\theta^2)\varphi\rangle-\int F_\theta(\Pi_\theta\varphi)dx\Big)dg_L
```
is invariant (Liouville's theorem, conservation of H<sub>θ</sub> and of ‖u‖).

**Observation of the low modes.** Let T ≥ 1 be fixed and let $`0<\sigma\le\frac1{100}`$, $`\nu=\sigma/20`$. For θ ≥ 4 put
```math
N=\theta^\nu,\quad K=\theta^\sigma,\quad J=\lceil TN^4\rceil,\quad \tau=T/J,\quad t_j=j\tau,\quad \varepsilon=N^{-1},\quad P=1_{|D|\le N},\quad P_c=1_{N<|D|\le K}.
```
Let u be a solution of $`(\mathrm S_\theta)`$ on [0,T]. The linearised equation along u is
```math
iZ_t+Z_{xx}=A_uZ,\qquad A_u(t)Z=V_0(1-\Pi_\theta^2)Z+\Pi_\theta\big(V_\theta(\Pi_\theta u(t))\,\Pi_\theta Z+U_\theta(\Pi_\theta u(t))\,\overline{\Pi_\theta Z}\big).\qquad(0.1)
```
For $`Y=(Y_1,\dots,Y_J)\in(\mathrm{ran}\,P)^J`$ let Z = Z<sub>Y</sub> be the following function on [0,T\]: $`Z(T^+)=0`$; for $`j=J,J-1,\dots,1`$
```math
Z(t_j^-)=(1-P)Z(t_j^+)+iY_j,\qquad(0.2)
```
and Z solves (0.1) on $`(t_{j-1},t_j)`$. So the high modes are continuous, and the observed modes |n| ≤ N may jump at the times t<sub>j</sub>; $`PZ(t_j^-)=iY_j`$.

**Condition (N\*)$`_{\theta,L,\sigma}`$ for the trajectory u:** *for all* $`Y\in(\mathrm{ran}\,P)^J`$
```math
\sum_{j=1}^J\|PZ_Y(t_j^-)\|^2\le\theta^{2\sigma}\Big\{\|P_cZ_Y(0)\|^2+\varepsilon^2\|PZ_Y(0)\|^2+\varepsilon^2\sum_{j=1}^J\|P\big(Z_Y(t_j^-)-Z_Y(t_j^+)\big)\|^2\Big\}.\qquad\text{(N*)}
```
In words: a solution of the linearised equation that vanishes at the time T can not be large in between if its modes up to K are small (by more than the factor θ<sup>−σ</sup>) at the time 0 and all its jumps are small. If all propagators S(t,s) of (0.1), $`s,t\in[0,T]`$, have a norm $`\le\theta^{\sigma/4}`$ on $`L^2(𝕋_L)`$, then (N\*) holds for large θ: with $`d_i=P(Z_Y(t_i^-)-Z_Y(t_i^+))`$ we have $`Z_Y(t_j^-)=\sum_{i\ge j}S(t_j,t_i)d_i`$, so the left side of (N\*) is $`\le\theta^{\sigma/2}J^2\sum_i\|d_i\|^2`$, and $`\theta^{\sigma/2}J^2N^2\le4T^2\theta^{\sigma/2}N^{10}=4T^2\theta^\sigma\le\theta^{2\sigma}`$. So (N\*) is weaker than "no growth": it only excludes that the *same* solution grows by a power of θ and is small again at the other end.

**Theorem 1 (conditional).** *Let p ≥ 3 be odd. There is σ<sub>p</sub> > 0 with the following property. Let T ≥ 1, and suppose that there are $`\sigma\in(0,\sigma_p]`$ and θ<sub>0</sub> such that for all θ ≥ θ<sub>0</sub> and all $`L\in2^{ℕ_0}`$ with* $`\exp((\log\theta)^{1/3})\le L\le\theta^{1+\frac1{64}}`$
```math
ℙ\big(\text{(N*)}_{\theta,L,\sigma}\text{ holds for the solution }u\text{ of (S}_\theta)\text{ with }\mathrm{Law}(u(0))=\mu_{\theta,L}\big)\ge1-(\log\theta)^{-4}.\qquad(0.3)
```
*Then the laws of u<sub>L</sub> on $`C([0,T]\timesℝ)`$ (locally uniform topology) converge weakly as L → ∞, $`L\in2^{ℕ_0}`$ (the full sequence). The limit is the law of a random continuous function u which solves (NLS) on $`[0,T]\timesℝ`$ in the sense of distributions, and $`\mathrm{Law}(u(t))=\mu`$ for all $`t\in[0,T]`$.*

*Remarks.* (a) If the right side of (0.3) is $`1-C\theta^{-c}`$, the proof gives a rate $`L^{-c'}`$ in the bounded Lipschitz metric on $`C([0,T]\times[-A,A])`$. (b) The theorem concerns the *law* only; convergence in probability on one probability space is not claimed, and what is missing for it if p > 6 (see "Relation to convergence in probability" in Section 7) is not touched. (c) The number σ is fixed. It is not necessary that the loss in (N\*) is smaller than every power of θ.

**Idea of the proof.** The equations $`(\mathrm S_\theta)`$ and $`(\mathrm S_{\theta+d\theta})`$ are compared at a *fixed observed path* $`y_j=Pu(t_j)+\varepsilon\xi_j`$. The change of the equation is compensated by a change of the *hidden* data: the modes $`N<|n|\le K`$ of u(0) and the observation noise ξ<sub>j</sub>. At a fixed observed path the linearised flow grows at most by a small power of θ (Lemma 2), because all growth takes place in the observed modes. (N\*) says that the compensation is possible with hidden data that change little. The cost is the change of the density of the hidden data; it is at most $`\theta^{-1-\frac1{16}}`$ per unit of θ even for the whole circle of length $`L\approx\theta^{1+\frac1{64}}`$, and this is longer than the distance which the waves of $`(\mathrm S_\theta)`$ can travel in the time T.

Constants C, c > 0 depend on p, T (and on further indicated parameters), they can change from line to line; C<sub>p</sub> depends on p only. $`\kappa:=\nu/(10^4p)`$ is a small number; so $`\theta^{C_p\kappa}\le N^{1/50}`$ as long as $`C_p\le200p`$, and all constants C<sub>p</sub> in exponents below are of this size. "For large θ" means $`\theta\ge\theta_1(p,T,\sigma)`$. Dyadic numbers: $`\lambda\in2^{ℕ_0}`$; P<sub>λ</sub> is a smooth Littlewood-Paley decomposition, $`1=\sum_{\lambda\ge1}P_\lambda`$, P<sub>λ</sub> lives on $`\frac\lambda2\le|k|\le2\lambda`$ (λ ≥ 2), P<sub>1</sub> on |k| ≤ 2; P<sub>≤λ</sub> for real λ > 0 is a smooth multiplier that is 1 on |k| ≤ λ and 0 on $`|k|\ge2\lambda`$ (a fixed smooth function of k/λ). All these multipliers have kernels with bounded L<sup>1</sup> norm. We write $`w=\Pi_\theta u`$, $`w'=\Pi_\theta'u`$, $`\Pi_\theta'=\partial_\theta\Pi_\theta`$; the symbol of Π′<sub>θ</sub> is supported in $`\frac\theta2\le|k|\le\theta`$ and bounded by Cθ<sup>−1</sup>.

---

## 1. Typical bounds

**Derivative of the Hamiltonian with respect to the cut-off.** Let $`e_\theta=\frac1{\pi}\int_{ℝ}\frac{m(k/\theta)\partial_\theta[m(k/\theta)]}{1+k^2}dk`$. Then $`|e_\theta|\le C\theta^{-2}`$ and $`\partial_\theta s_\theta=-\frac12e_\theta`$. Since $`\Delta F_\theta=4\partial_z\partial_{\bar z}F_\theta=2V_\theta`$, we get $`\partial_\theta F_\theta=-e_\theta V_\theta`$ and
```math
𝒬_\theta(u):=\partial_\theta H_\theta(u)=-V_0\langle w,w'\rangle+\langle f_\theta(w),w'\rangle-e_\theta\int V_\theta(w)dx,\qquad(1.1)
```
```math
q_\theta(u):=\nabla𝒬_\theta(u)=\Pi_\theta\big[Df_\theta(w)[w']-V_0w'-2e_\theta\partial_{\bar z}V_\theta(w)\big]+\Pi'_\theta\big[f_\theta(w)-V_0w\big].\qquad(1.2)
```
For a polynomial R in $`(z,\bar z)`$ let
```math
\Gamma_R(u)=R(w)\,\overline{w'}-e_\theta(\partial_zR)(w).
```
On frequencies ≤ θ/4 we have Π<sub>θ</sub> = 1, $`\Pi'_\theta=0`$, and Π<sub>θ</sub> w′ has only frequencies ≥ θ/2. As $`\partial_zU_\theta=\partial_{\bar z}V_\theta`$ and V<sub>θ</sub> is real,
```math
P_\lambda q_\theta(u)=P_\lambda\big[\Gamma_{U_\theta}(u)+\overline{\Gamma_{V_\theta}(u)}\big]\qquad(\lambda\le\theta/8).\qquad(1.3)
```
In the same way, for the second derivative of 𝒬<sub>θ</sub> (used in Section 4),
```math
D^2𝒬_\theta(u)[a,b]=\mathrm{Re}\int\Big\{\big[(V_\theta-V_0)\Pi a+U_\theta\overline{\Pi a}\big]\overline{\Pi'b}+\big[(V_\theta-V_0)\Pi b+U_\theta\overline{\Pi b}\big]\overline{\Pi'a}\Big\}dx+\mathrm{Re}\int\Big\{\Gamma_{f_{zz}}\,\Pi a\,\Pi b+\Gamma_{f_{z\bar z}}\big(\Pi a\,\overline{\Pi b}+\overline{\Pi a}\,\Pi b\big)+\Gamma_{f_{\bar z\bar z}}\overline{\Pi a}\,\overline{\Pi b}\Big\}dx,\qquad(1.4)
```
with Π = Π<sub>θ</sub>, $`f_{zz}=\partial_z^2f_\theta`$ etc., $`V_\theta=V_\theta(w)`$; here one uses $`\partial_zf_{zz}=\partial_z^2V_\theta`$, $`\partial_zf_{z\bar z}=\partial_z\partial_{\bar z}V_\theta`$, $`\partial_zf_{\bar z\bar z}=\partial_{\bar z}^2V_\theta`$, so that the terms with e<sub>θ</sub> add up to $`-e_\theta\int D^2V_\theta(w)[\Pi a,\Pi b]dx`$.

Let ℛ<sub>θ</sub> be the finite set of all partial derivatives of f<sub>θ</sub> of order ≥ 1.

**Definition.** $`𝒯_\theta=𝒯_{\theta,L}`$ is the set of all $`u\in L^2(𝕋_L)`$ with
* (T1) $`\|P_\lambda u\|_{L^\infty}\le\lambda^{-1/2}\theta^\kappa`$ for all dyadic λ ≤ 4θ;
* (T2) $`\|P_\lambda\Gamma_R(u)\|_{L^\infty}\le\theta^{-5/2+\kappa}\lambda^{1/2}`$ for all dyadic λ ≤ θ/8 and all $`R\inℛ_\theta`$;
* (T3) $`\|P_{\le\theta^{-1/3}}(V_\theta(w)-V_0)\|_{L^\infty}\le(\theta^{-1/6}+L^{-1/2})\theta^\kappa`$;
* (T4) $`|𝒬_\theta(u)-𝔼_{\mu_{\theta,L}}𝒬_\theta|\le L^{1/2}\theta^{-5/2+\kappa}`$.

**Lemma 1.** *Let u be the solution of $`(\mathrm S_\theta)`$ with $`\mathrm{Law}(u(0))=\mu_{\theta,L}`$, $`1\le L\le\theta^2`$. For every B ≥ 1: $`ℙ(u(t)\in𝒯_\theta\ \forall t\in[0,T])\ge1-C_B\theta^{-B}`$, where C<sub>B</sub> depends on $`B,p,T,\sigma`$.*

*Proof.* *(a) Tools.* Under $`\mu_{\theta,L}`$ the coefficients $`(u_n)_{|n|\le8\theta}`$ of $`u=\sum u_ne_n`$ have the density $`c\exp(-\frac12\sum\langle n\rangle^2|u_n|^2-𝒱(u))`$, $`𝒱(u)=\frac12V_0\langle u,(1-\Pi_\theta^2)u\rangle+\int F_\theta(\Pi_\theta u)`$, and 𝒱 is even and convex (V<sub>0</sub> ≥ 0, $`0\le\Pi_\theta^2\le1`$). With $`𝒞=(1+D^2)^{-1}`$ we use the inequalities of Brascamp and Lieb: for linear functionals ℓ and q ≥ 1 (this is (Q3) in `RESULT.md`), and for smooth G of polynomial growth [H. J. Brascamp, E. H. Lieb, J. Funct. Anal. 22 (1976), 366-389, Theorem 4.1: $`\mathrm{Var}(G)\le𝔼\langle(\mathrm{Hess}\,\Phi)^{-1}\nabla G,\nabla G\rangle`$ for a density e<sup>−Φ</sup> with a strictly convex function Φ ∈ C<sup>2</sup> which has a minimum; here only finitely many modes occur, and $`\mathrm{Hess}\,\Phi\ge1+D^2=𝒞^{-1}`$],
```math
𝔼_{\mu_{\theta,L}}|\ell(u)|^q\le𝔼_{g_L}|\ell(u)|^q,\qquad \mathrm{Var}(G)\le𝔼\|𝒞^{1/2}\nabla G\|^2 .\qquad(1.5)
```
Applying the second one to powers of G−𝔼G gives by induction, for real G and $`q=2,4,8,\dots`$,
```math
\|G-𝔼G\|_{L^q(\Omega)}\le C_q\big\|\,\|𝒞^{1/2}\nabla G\|\,\big\|_{L^q(\Omega)}.\qquad(1.6)
```
(If 𝔼G = 0: $`𝔼|G|^{2q}\le(𝔼|G|^q)^2+q^2\,𝔼|G|^{2q-2}\|𝒞^{1/2}\nabla G\|^2`$, then Hölder and Young.) From (1.5), for all x, y, dyadic λ ≤ 4θ, q < ∞:
```math
\|P_\lambda u(x)\|_{L^q(\Omega)}\le C_q\lambda^{-1/2},\quad \|w(x)\|_{L^q(\Omega)}\le C_q,\quad\|w(x)-w(y)\|_{L^q(\Omega)}\le C_q|x-y|^{1/2},\quad\|w'(x)\|_{L^q(\Omega)}\le C_q\theta^{-3/2}.\qquad(1.7)
```
Hence for every polynomial R (with coefficients bounded by a constant, as for $`R\inℛ_\theta`$)
```math
\|(P_{\rm hi}R(w))(x)\|_{L^q(\Omega)}\le C_q\theta^{-1/2},\qquad \|\Gamma_R(u)(x)\|_{L^q(\Omega)}\le C_q\theta^{-3/2},\qquad(1.8)
```
where P<sub>hi</sub> is a smooth multiplier which is 1 on $`|k|\ge\theta/4`$ and 0 on $`|k|\le\theta/8`$.

*(b) Cancellation in Γ<sub>R</sub>. Claim: if $`\psi\in L^2(𝕋_L)`$ has only frequencies ≤ θ/4, then*
```math
\Big\|\int\psi\,\Gamma_R(u)dx\Big\|_{L^{2q}(\Omega)}\le C_q\big(\theta^{-5/2}\|\psi\|_{L^2}+\theta^{-4}\|\psi\|_{L^1}\big)\qquad(q\inℕ).\qquad(1.9)
```
For smooth G = G(u) of polynomial growth, integration by parts gives
```math
𝔼[\bar u_nG]=\langle n\rangle^{-2}\,𝔼\big[2\partial_{u_n}G-\overline{h_n}\,G\big],\qquad h=\nabla𝒱(u)=V_0(1-\Pi_\theta^2)u+\Pi_\theta f_\theta(w).\qquad(1.10)
```
Let $`c_1(n)=2\langle n\rangle^{-2}m(\tfrac n\theta)\partial_\theta m(\tfrac n\theta)`$ and $`c_2(n)=2\langle n\rangle^{-2}(\partial_\theta m(\tfrac n\theta))^2`$; so $`|c_1|\le C\theta^{-3}`$, $`|c_2|\le C\theta^{-4}`$, and both live on $`\frac\theta2\le|n|\le\theta`$. Let $`𝖢`$ be the multiplier with symbol $`\langle n\rangle^{-2}\partial_\theta m(\frac n\theta)`$; its kernel has L<sup>1</sup> norm $`\le C\theta^{-3}`$. Let $`X=\int\psi\Gamma_R(u)dx`$ and apply (1.10) with the functional $`R(w)(x)G`$ in place of G to $`\overline{w'}(x)=(2\pi L)^{-1/2}\sum_n\partial_\theta m(\frac n\theta)\bar u_ne^{-inx}`$, where $`G=\bar X^qX^{q-1}`$. The derivative $`\partial_{u_n}`$ of the factor R(w)(x) produces $`e_\theta^L\,\partial_zR(w)(x)`$ with $`e_\theta^L=(2\pi L)^{-1}\sum_nc_1(n)`$, and $`|e^L_\theta-e_\theta|\le C_B\theta^{-B}`$ for all B by Poisson summation (c<sub>1</sub> is smooth on the scale θ, and L ≥ 1). So the main term cancels against $`-e_\theta\partial_zR`$ and
```math
𝔼|X|^{2q}=q\,𝔼\big[|X|^{2q-2}𝖡_1\big]+(q-1)𝔼\big[\bar X^qX^{q-2}𝖡_2\big]-𝔼\Big[\bar X^qX^{q-1}\int\psi R(w)\overline{𝖢h}\,dx\Big]+(e_\theta^L-e_\theta)𝔼\Big[\bar X^qX^{q-1}\int\psi\,\partial_zR(w)dx\Big],
```
where, with $`[g]_n=\int g\,\overline{e_n}dx`$ and $`\bar R(z)=\overline{R(z)}`$,
```math
𝖡_2=\sum_nc_1(n)[\psi R(w)]_n[\psi\Gamma_{\partial_zR}(u)]_{-n},\qquad 𝖡_1=\sum_nc_2(n)\big|[\psi R(w)]_n\big|^2+\sum_nc_1(n)[\psi R(w)]_n\big[\bar\psi\big((\partial_z\bar R)(w)w'-e_\theta\partial_z\partial_{\bar z}\bar R(w)\big)\big]_{-n}.
```
Since ψ has frequencies ≤ θ/4, for $`|n|\ge\theta/2`$ we can replace ψR(w) by $`\psi P_{\rm hi}R(w)`$. By (1.8) and Minkowski's inequality $`\|\,\|\psi P_{\rm hi}R(w)\|_{L^2_x}\|_{L^q(\Omega)}\le C_q\theta^{-1/2}\|\psi\|_{L^2}`$, and the brackets with w′ or Γ have L<sup>2</sup><sub>x</sub> norms with moments $`\le C_q\theta^{-3/2}\|\psi\|_{L^2}`$. So $`\|𝖡_1\|_{L^q(\Omega)}+\|𝖡_2\|_{L^q(\Omega)}\le C_q(\theta^{-4-1}+\theta^{-3-\frac12-\frac32})\|\psi\|_{L^2}^2=2C_q\theta^{-5}\|\psi\|^2_{L^2}`$. In the third term $`𝖢h`$ has only frequencies in $`[\frac\theta2,\theta]`$, so again R(w) can be replaced by $`P_{\rm hi}R(w)`$ and h by $`V_0(1-\Pi_\theta^2)P_{\frac\theta2\le\cdot\le\theta}u+\Pi_\theta P_{\rm hi}f_\theta(w)`$, whose values at a point have moments $`\le C_q\theta^{-1/2}`$; so the integral has the $`L^{2q}(\Omega)`$ norm $`\le C_q\theta^{-\frac12-3-\frac12}\|\psi\|_{L^1}`$. The last term is smaller. With $`a=\theta^{-5/2}\|\psi\|_{L^2}`$, $`b=\theta^{-4}\|\psi\|_{L^1}`$ and $`𝗑=\|X\|_{L^{2q}(\Omega)}`$ Hölder's inequality gives $`𝗑^{2q}\le C_q(a^2𝗑^{2q-2}+b\,𝗑^{2q-1})`$, i.e. (1.9).

*(c) Moments of q<sub>θ</sub>.* The kernel ψ of P<sub>λ</sub> has $`\|\psi\|_{L^2}\le C\lambda^{1/2}`$, $`\|\psi\|_{L^1}\le C`$. By (1.9), (1.3), (1.2) and (1.8)
```math
\|P_\lambda\Gamma_R(u)(x)\|_{L^q(\Omega)}+\|P_\lambda q_\theta(u)(x)\|_{L^q(\Omega)}\le C_q\theta^{-5/2}\lambda^{1/2}\ \ (\lambda\le\tfrac\theta8),\qquad\|P_\lambda q_\theta(u)(x)\|_{L^q(\Omega)}\le C_q\theta^{-3/2}\ \ (\lambda\ge\tfrac\theta8).\qquad(1.11)
```
Hence $`\|𝒞^{1/2}q_\theta(u)\|^2\le C\sum_\lambda\lambda^{-2}\|P_\lambda q_\theta(u)\|^2`$ has moments $`\le C_qL(\sum_\lambda\lambda^{-1}\theta^{-5}+\theta^{-2-3})`$, and by (1.6)
```math
\|𝒬_\theta(u)-𝔼𝒬_\theta\|_{L^q(\Omega)}\le C_qL^{1/2}\theta^{-5/2}.\qquad(1.12)
```

*(d) The mean of V<sub>θ</sub>.* Let $`\Xi(\theta)=𝔼_{\mu_{\theta,L}}V_\theta(w(0))`$. As $`\partial_\theta V_\theta=-\frac12e_\theta\Delta V_\theta=-2e_\theta\partial_z\partial_{\bar z}V_\theta`$ and $`\partial_\theta\log(d\mu_{\theta,L}/dg_L)=-(𝒬_\theta-𝔼𝒬_\theta)`$,
```math
\Xi'(\theta)=2\,\mathrm{Re}\,𝔼\,\Gamma_{\partial_{\bar z}V_\theta}(u)(0)-\mathrm{Cov}\big(V_\theta(w(0)),𝒬_\theta(u)\big).
```
By translation invariance and (1.9) with $`\psi=(2\pi L)^{-1}`$ the first term is $`O(\theta^{-5/2})`$, by (1.12) the second one is $`O(L^{1/2}\theta^{-5/2})`$. For θ → ∞ (with L fixed) $`\Xi(\theta)\to𝔼_{\mu_L}V(\varphi(0))`$. So $`|\Xi(\theta)-𝔼_{\mu_L}V(\varphi(0))|\le CL^{1/2}\theta^{-3/2}`$. Finally $`𝔼_{\mu_L}V(\varphi(0))=\mathrm{Tr}(Ve^{-2\pi L𝖧})/\mathrm{Tr}(e^{-2\pi L𝖧})`$ with $`𝖧=-\frac12\Delta+\frac12|z|^2+F(z)`$ on $`L^2(ℝ^2)`$. $`𝖧`$ has a simple lowest eigenvalue with a gap, and $`e^{-𝖧/2}`$ and $`Ve^{-𝖧/2}`$ are Hilbert-Schmidt operators (their kernels are bounded by the Mehler kernel). So this number converges to its limit V<sub>0</sub> with an error $`Ce^{-cL}`$. Together: $`|\Xi(\theta)-V_0|\le C(L^{1/2}\theta^{-3/2}+e^{-cL})\le C(\theta^{-1/2}+L^{-1/2})`$.

*(e) Conclusion.* Let ϱ be the kernel of $`P_{\le\theta^{-1/3}}`$ on 𝕋<sub>L</sub>; $`\|\varrho\|_{L^2}\le C(\theta^{-1/6}+L^{-1/2})`$. For $`G=P_{\le\theta^{-1/3}}V_\theta(w)(x)`$ we have $`\|𝒞^{1/2}\nabla G\|\le\|\varrho(x-\cdot)\nabla V_\theta(w)\|_{L^2}`$, so by (1.6) and (d) the quantity in (T3) at one point x has moments $`\le C_q(\theta^{-1/6}+L^{-1/2})`$. By (1.7), (1.11), (1.12) all quantities in (T1) to (T4) at one point x and one time t (the law of u(t) is $`\mu_{\theta,L}`$) have all moments bounded by a constant times the claimed bound without θ<sup>κ</sup>. By Chebyshev's inequality with large q the bounds hold with $`\frac12\theta^{\kappa}`$ on a grid of $`\theta^{100p}`$ points (t,x) with probability $`\ge1-C_B\theta^{-B}`$, and between the grid points one uses that the quantities depend only on the modes ≤ 8θ of u, whose derivatives with respect to t and x are bounded by powers of θ with the same probability. □

**Consequences of (T1) alone.** Let u satisfy (T1). Then, for all polynomials $`R\inℛ_\theta\cup\{f_\theta\}`$, all dyadic λ, all M > 0 in (1.14) and all $`1\le M\le\theta^{1/2}`$ in (1.15) and (1.16) (for large θ, so that $`\theta^{1/2}\le\theta/(32p)`$):
```math
\|w\|_{L^\infty}\le C\theta^\kappa,\quad\|w'\|_{L^\infty}\le C\theta^{-\frac32+\kappa},\quad\|R(w)\|_{L^\infty}\le C\theta^{C_p\kappa},\quad\|P_\lambda R(w)\|_{L^\infty}\le C\lambda^{-1/2}\theta^{C_p\kappa},\qquad(1.13)
```
```math
\|R(w)-R(w_{\le M})\|_{L^\infty}\le CM^{-1/2}\theta^{C_p\kappa},\qquad w_{\le M}:=P_{\le M}w,\qquad(1.14)
```
```math
\big\|P_{\rm hi}\big\{R(w)-\partial_zR(w_{\le M})w_h-\partial_{\bar z}R(w_{\le M})\overline{w_h}\big\}\big\|_{L^\infty}\le CM^{-1/2}\theta^{-1/2+C_p\kappa},\qquad w_h:=(1-P_{\le\theta/(32p)})w.\qquad(1.15)
```
In particular $`\|V_\theta(w)\|_{C^{1/2}}+\|U_\theta(w)\|_{C^{1/2}}\le C\theta^{C_p\kappa}`$ (Hölder norm). If u solves $`(\mathrm S_\theta)`$ and satisfies (T1) at every time, then
```math
\|\partial_tw_{\le M}\|_{L^\infty}\le CM^{3/2}\theta^{C_p\kappa}.\qquad(1.16)
```
*Proof.* (1.14) and the first three bounds are clear. $`R(w_{\le\lambda/(8p)})`$ is a polynomial of degree ≤ p and has only frequencies ≤ λ/4, so $`P_\lambda R(w)=P_\lambda[R(w)-R(w_{\le\lambda/(8p)})]`$, and (1.14) gives the fourth bound. For (1.15) expand R(w) around w<sub>≤M</sub> in the pieces $`w-w_{\le M}=w_{\rm mid}+w_h`$. Terms without the factor w<sub>h</sub> have only frequencies $`\le p\cdot\frac{\theta}{16p}`$ and are annihilated by P<sub>hi</sub>. Terms with at least two factors from $`\{w_{\rm mid},w_h\}`$, one of which is w<sub>h</sub>, are $`\le C\theta^{C_p\kappa}\|w_h\|_\infty(\|w_{\rm mid}\|_\infty+\|w_h\|_\infty)\le C\theta^{C_p\kappa}\theta^{-1/2}M^{-1/2}`$. The other terms are the two linear ones. (1.16) follows from $`i\partial_tw_{\le M}=P_{\le M}\Pi_\theta(-u_{xx}+V_0(1-\Pi_\theta^2)u+\Pi_\theta f_\theta(w))`$ and (T1). □

---

## 2. The linearised flow at a fixed observed path grows at most by a small power

In this section u is a solution of $`(\mathrm S_\theta)`$ on [0,T] such that u(t) satisfies (T1), with 2θ<sup>κ</sup> in place of θ<sup>κ</sup>, for all $`t\in[0,T]`$. We write $`V_\theta,U_\theta`$ for $`V_\theta(w(t)),U_\theta(w(t))`$, and $`\|v\|_{H^s}=\|\langle D\rangle^sv\|`$.

**Lemma 2.** *Let θ be large, $`0\le s\le\frac12-\kappa`$. Let $`v:[0,T]\to H^s(𝕋_L)`$ satisfy $`iv_t+v_{xx}=A_uv+g`$ on each interval $`(t_{j-1},t_j)`$, let (1−P)v be continuous on [0,T], and let $`Pv(t_j^+)=p_j`$ for $`0\le j\le J-1`$. Then*

*(a)* $`\sup_t\|v(t)\|\le\theta^{C_p\kappa}\big(\|(1-P)v(0)\|+\max_j\|p_j\|+\int_0^T\|g\|dt\big)`$;

*(b)* $`\sup_t\|v(t)\|_{H^s}\le N\theta^{C_p\kappa}\big(\|(1-P)v(0)\|_{H^s}+\max_j\|p_j\|+\int_0^T\|g\|_{H^s}dt\big)`$;

*(c) if $`v(0^+)=0`$ and all p<sub>j</sub> = 0, then* $`\sup_t\|v(t)\|_{H^{-s}}\le N\theta^{C_p\kappa}\int_0^T\|g\|_{H^{-s}}dt`$.

*(d) (a), (b), (c) hold also for the backward problem: (1−P)v continuous, $`v(T^+)=0`$ or $`(1-P)v(T)`$ given, and $`Pv(t_j^-)`$ given for 1 ≤ j ≤ J.*

*Proof.* *Weights.* Let λ<sub>0</sub> = 1, and for s > 0 let λ<sub>s</sub> be a smooth even function with $`\lambda_s(k)=(8N)^s`$ for $`|k|\le4N`$, $`\lambda_s(k)=|k|^s`$ for $`|k|\ge16N`$, $`|\lambda_s^{(j)}(k)|\le C_j|k|^{s-j}`$ for $`|k|\geq 4N`$. The kernel of $`\lambda_s(D)-(8N)^s`$ is bounded by $`C|x|^{-1-s}(1+N|x|)^{-2}`$. So by Schur's test, for a function W on 𝕋<sub>L</sub>,
```math
\|[\lambda_s(D),W]\|_{L^2\to L^2}\le C\|W\|_{C^{1/2}}\int|z|^{-1-s+\frac12}(1+N|z|)^{-2}dz\le C\kappa^{-1}\|W\|_{C^{1/2}} .\qquad(2.1)
```
(The integral is $`\le C/(\frac12-s)`$. So Lemma 2 holds for every fixed $`s<\frac12`$, with $`(\frac12-s)^{-1}`$ in place of κ<sup>−1</sup> here.)
λ<sub>s</sub>(D) commutes with $`P,\Pi_\theta,D^2`$. Let $`r=(1-P)v`$, z = Pv, $`𝖱=\lambda_s(D)r`$. Then
```math
𝖱_t=-iD^2𝖱+\rho,\qquad\rho=-i(1-P)\lambda_s(D)(A_uv+g).
```
*Energy.* $`\frac12\frac d{dt}\|𝖱\|^2=\langle𝖱,\rho\rangle`$. The multiplier $`V_0(1-\Pi^2_\theta)`$ and the real function V<sub>θ</sub> give no contribution up to the commutator:
```math
\langle𝖱,-i\lambda_s\Pi_\theta(V_\theta\Pi_\theta r)\rangle=\langle\Pi_\theta𝖱,-i[\lambda_s,V_\theta]\Pi_\theta r\rangle ,\qquad \langle𝖱,-i\lambda_s\Pi_\theta(U_\theta\overline{\Pi_\theta r})\rangle=\mathrm{Re}\int i\bar U_\theta(\Pi_\theta𝖱)^2dx+\langle\Pi_\theta𝖱,-i[\lambda_s,U_\theta]\overline{\Pi_\theta r}\rangle .
```
(On the circle ∫ is over 𝕋<sub>L</sub>. Here $`\mathrm{Re}\int a\,\overline{(-iU\bar a)}=\mathrm{Re}\int i\bar Ua^2`$.) Split $`U_\theta=U_1+U_2`$ with $`U_1=U_\theta(w_{\le N'})`$, $`N'=N^{6/5}`$. By (1.14) $`\|U_2\|_\infty\le CN'^{-1/2}\theta^{C_p\kappa}\le N^{-1/2}`$. For U<sub>1</sub> let
```math
ℬ(t)=\int_0^\infty\int\bar U_1(t)\,\big(\Pi_\theta e^{-\varsigma D^2}𝖱(t)\big)^2dx\,d\varsigma .
```
$`𝖱`$ has only frequencies |k| > N, so $`|ℬ|\le\|U_1\|_\infty\|𝖱\|^2/(2N^2)`$. With $`𝖱_t=-iD^2𝖱+\rho`$ and $`\int_0^\infty\partial_\varsigma(\dots)d\varsigma`$ we find
```math
\frac d{dt}ℬ=-i\int\bar U_1(\Pi_\theta𝖱)^2dx+ℬ_1+ℬ_2,\qquad|ℬ_1|\le\frac{\|\partial_tU_1\|_\infty}{2N^2}\|𝖱\|^2,\quad|ℬ_2|\le\frac{\|U_1\|_\infty}{N^2}\|𝖱\|\|\rho\| .
```
By (1.16) $`\|\partial_tU_1\|_\infty\le CN'^{3/2}\theta^{C_p\kappa}=CN^{9/5}\theta^{C_p\kappa}`$. By (2.1), $`\|\rho\|\le\theta^{C_p\kappa}(\|𝖱\|+N^s\|z\|+\|v\|)+\|\lambda_s(D)g\|`$. So $`E=\frac12\|𝖱\|^2+\mathrm{Re}\,ℬ`$ satisfies $`|E-\frac12\|𝖱\|^2|\le N^{-1}\|𝖱\|^2`$ and
```math
\Big|\frac{dE}{dt}\Big|\le N^{-1/10}\|𝖱\|^2+\|𝖱\|\Big\{\theta^{C_p\kappa}\big(N^s\|z\|+1_{s>0}\|v\|\big)+2\|\lambda_s(D)g\|\Big\}\qquad(2.2)
```
(for s = 0 the commutators vanish). E is continuous in t, as $`𝖱`$ is. For large θ this gives
```math
\sup_t\|𝖱\|\le3\|𝖱(0)\|+\theta^{C_p\kappa}\big(N^s\sup_t\|z\|+1_{s>0}\sup_t\|v\|\big)+C\int_0^T\|\lambda_s(D)g\|dt.\qquad(2.3)
```
*The observed modes.* On $`(t_j,t_{j+1})`$ $`z_t=-iD^2z-iP(A_uv+g)`$, so $`\|z(t)\|\le\|p_j\|+\tau\theta^{C_p\kappa}\sup\|v\|+\int\|g\|`$. As $`\tau\le N^{-4}`$, for s = 0 this and (2.3) give (a). For s > 0 insert (a) in (2.3) and use $`\|v\|_{H^s}\le C\|\lambda_s(D)v\|\le C(\|𝖱\|+N^s\|z\|)`$, $`\|\lambda_s(D)v\|\le CN^{1/2}\|v\|_{H^s}`$; this is (b).

*(d)* If v solves the backward problem along u, then $`\bar v(T-t)`$ solves the forward problem along $`\bar u(T-t)`$, which is a solution of $`(\mathrm S_\theta)`$ with (T1).

*(c)* Let $`t_*\in(0,T]`$, ψ ∈ H<sup>s</sup>, and let Z solve $`iZ_t+Z_{xx}=A_uZ`$ on $`[0,t_*]`$ (between the times t<sub>j</sub>) with $`Z(t_*)=\psi`$, (1−P)Z continuous, $`PZ(t_j^-)=0`$ for $`t_j<t_*`$. $`D^2+A_u`$ is symmetric with respect to ⟨·,·⟩. Hence $`\frac d{dt}\langle iv,Z\rangle=\langle g,Z\rangle`$ between the times t<sub>j</sub>. At t<sub>j</sub> the quantity $`\langle iv,Z\rangle`$ does not jump, since on both sides it is equal to $`\langle i(1-P)v(t_j),(1-P)Z(t_j)\rangle`$. So $`\langle iv(t_*),\psi\rangle=\int_0^{t_*}\langle g,Z\rangle dt`$, and (c) follows from (b) for Z (apply (d) on $`[0,t_*]`$; a last interval that is shorter than τ does no harm). □

---

## 3. Change of the hidden data at a fixed observed path

**Set-up for one block.** Fix Θ ≥ θ<sub>0</sub> large and $`L\le\Theta^{1+\frac1{64}}`$. θ runs through [Θ,2Θ]; the parameters $`N,K,J,\tau,\varepsilon,P,P_c`$ are those of Θ and do not depend on θ. (The results of Section 2 hold with these parameters for all $`\theta\in[\Theta,2\Theta]`$.) Let 𝒳 be the space of functions on 𝕋<sub>L</sub> with frequencies ≤ 2Θ; the modes $`|n|>2\Theta`$ play no role. ρ<sub>θ</sub> is the density of $`\mu_{\theta,L}`$ on 𝒳 with respect to the Lebesgue measure. Let $`\xi_0,\dots,\xi_J`$ be independent white noises in ran P (density $`\gamma(\xi)=c\,e^{-\frac12\sum\|\xi_j\|^2}`$), independent of u(0), and
```math
y_j=Pu(t_j)+\varepsilon\xi_j,\qquad 0\le j\le J,
```
where u solves $`(\mathrm S_\theta)`$, $`\mathrm{Law}(u(0))=\mu_{\theta,L}`$. We write $`𝐏_\theta,𝐄_\theta`$ for the law of $`(u(0),\xi)`$ and $`h=(h_\perp,\xi_0,\dots,\xi_J)`$ with $`h_\perp=(1-P)u(0)`$ for the *hidden data*.

For arbitrary $`y\in(\mathrm{ran}\,P)^{J+1}`$ and hidden data h let $`u=u^\theta[y,h]`$ be the function on [0,T] with
```math
u(0^+)=y_0-\varepsilon\xi_0+h_\perp,\quad (1-P)u\ \text{continuous},\quad Pu(t_j^+)=y_j-\varepsilon\xi_j\ (1\le j\le J-1),\quad\text{(S}_\theta)\ \text{on each }(t_j,t_{j+1}),
```
and let $`C_j=C_j^\theta(y,h)=Pu(t_j^-)+\varepsilon\xi_j`$, 1 ≤ j ≤ J. C<sub>j</sub> depends only on $`y_0,\dots,y_{j-1}`$ and h. If the *constraints* $`y_j=C_j`$ hold for 1 ≤ j ≤ J, then u has no jumps and is the solution of $`(\mathrm S_\theta)`$, observed at y. All these functions are C<sup>∞</sup> in (θ,y,h). The map $`(u(0),\xi)\mapsto(y_0,h)`$ preserves the Lebesgue measure. So for bounded continuous G with compact support, with $`\tilde\rho_\theta(y_0,h)=\rho_\theta(y_0-\varepsilon\xi_0+h_\perp)\gamma(\xi)`$ and a smooth approximation η<sub>ϵ</sub> of the delta function on $`(\mathrm{ran}\,P)^J`$,
```math
𝐄_\theta\,G(y,h)=\lim_{\epsilon\to0}\int dy\int dh\ \tilde\rho_\theta(y_0,h)\,\eta_\epsilon\big((y_j-C_j)_{1\le j\le J}\big)\,G(y,h).\qquad(3.1)
```

**Lemma 3 (identity).** *Let ℋ be a linear subspace of the space of hidden data, let $`\chi=\chi(\theta;y,h)`$ be bounded and Lipschitz, with a support on which $`(y_0,\dots,y_{J-1},h)`$ is bounded, and let $`\varkappa=\varkappa(\theta;y,h)\inℋ`$ be defined and C<sup>1</sup> in a neighbourhood of supp χ, with*
```math
D_hC_j[\varkappa]=-\partial_\theta C_j\quad(1\le j\le J)\ \text{ in this neighbourhood}.\qquad(3.2)
```
*Then for every bounded measurable g(y) and* $`\Theta\le\theta_1<\theta_2\le2\Theta`$
```math
𝐄_{\theta_2}[g\chi]-𝐄_{\theta_1}[g\chi]=\int_{\theta_1}^{\theta_2}𝐄_\theta\big[g\,(\chi\,𝔇+\partial_\theta\chi+\varkappa\cdot\nabla_h\chi)\big]d\theta,\qquad 𝔇=\partial_\theta\log\tilde\rho_\theta+\varkappa\cdot\nabla_h\log\tilde\rho_\theta+\mathrm{div}_h\varkappa.\qquad(3.3)
```
*Here all derivatives $`\partial_\theta,\nabla_h,\mathrm{div}_h`$ are taken at fixed y. For a Lipschitz function χ the sum $`\partial_\theta\chi+\varkappa\cdot\nabla_h\chi`$ means the derivative of χ in the direction (1,0,ϰ) in the space of the (θ,y,h); it exists at almost all points of the constraint set (parametrised by $`(\theta,y_0,h)`$).*

*Proof.* Let g be continuous and bounded. For fixed ϵ and with $`\delta_\epsilon=\eta_\epsilon(y-C)`$, $`\frac d{d\theta}\int\int\tilde\rho\chi\delta_\epsilon g=\int\int g\{\partial_\theta(\tilde\rho\chi)\delta_\epsilon-\tilde\rho\chi\,\nabla\eta_\epsilon\cdot\partial_\theta C\}`$, and $`0=\int dh\,\mathrm{div}_h(\tilde\rho\chi\varkappa\,\delta_\epsilon)=\int dh\{\mathrm{div}_h(\tilde\rho\chi\varkappa)\delta_\epsilon-\tilde\rho\chi\nabla\eta_\epsilon\cdot D_hC[\varkappa]\}`$. By (3.2) the sum of the two is $`\int\int g\{\partial_\theta(\tilde\rho\chi)+\mathrm{div}_h(\tilde\rho\chi\varkappa)\}\delta_\epsilon`$. Integrate in θ, let ϵ → 0 and divide by ρ̃. (This is for smooth χ. For Lipschitz χ put $`z_j=y_j-C_j`$. Since C<sub>j</sub> depends only on $`\theta,y_0,\dots,y_{j-1},h`$, the variables $`(\theta,y_0,h,z)`$ are smooth coordinates, the constraint set is {z = 0}, and where (3.2) holds the vector field (1,0,ϰ) in the space of the (θ,y,h) does not change z. Let $`\chi^*(\theta,y_0,h)`$ be the restriction of χ to {z = 0}, extended by reflection in θ across θ<sub>1</sub> and θ<sub>2</sub>, let χ<sup>\*</sup><sub>ϵ</sub> be a mollification of χ<sup>\*</sup>, let $`\zeta\in C_c^\infty`$ be 1 near 0, and $`\chi_{r,\epsilon}=\zeta(z/r)\,\chi^*_\epsilon(\theta,y_0,h)`$. The set $`\mathrm{supp}\,\chi\cap\{z=0\}`$ is compact, because $`(y_0,\dots,y_{J-1},h)`$ is bounded on supp χ and $`y_J=C_J`$ on {z = 0}. So for small r and ϵ the support of $`\chi_{r,\epsilon}`$ (for $`\theta\in[\theta_1,\theta_2]`$) lies in the neighbourhood of supp χ in which ϰ is defined and (3.2) holds, and (3.3) is true for $`\chi_{r,\epsilon}`$. Only the values on {z = 0} enter in (3.3). There $`(\partial_\theta+\varkappa\cdot\nabla_h)\chi_{r,\epsilon}`$ is the derivative of χ<sup>\*</sup><sub>ϵ</sub> along a tangential vector field; for ϵ → 0 it is bounded and converges at almost all points $`(\theta,y_0,h)`$ to the derivative of χ<sup>\*</sup> along this field, by Rademacher's theorem. At these points this is also the derivative of χ in the direction (1,0,ϰ), that is, $`\partial_\theta\chi+\varkappa\cdot\nabla_h\chi`$: the point $`(\theta+s,y,h+s\varkappa)`$ has the distance O(s<sup>2</sup>) from the point of {z = 0} with the coordinates $`(\theta+s,y_0,h+s\varkappa)`$, and χ is Lipschitz. As $`\chi^*_\epsilon\to\chi^*`$ uniformly, (3.3) for χ follows by dominated convergence.) For bounded measurable g use approximation in L<sup>1</sup> of the finite measure $`\mathrm{Law}_{\theta_1}(y)+\mathrm{Law}_{\theta_2}(y)+\int\mathrm{Law}_\theta(y)d\theta`$. □

It is important that div<sub>h</sub> is taken at fixed y: no derivative of a later observation with respect to an earlier one appears.

**First variation.** Let $`ℋ=\mathrm{ran}\,P_c\oplus(\mathrm{ran}\,P)^{J+1}`$ (changes of the modes $`N<|n|\le K`$ of h<sub>⊥</sub> and of $`\xi_0,\dots,\xi_J`$), a real Hilbert space with the L<sup>2</sup> norms, and $`𝒴=(\mathrm{ran}\,P)^J`$. For large Θ
```math
\dimℋ+\dim𝒴\le CL\Theta^{2\sigma}.\qquad(3.4)
```
For $`a=(a_\perp,\alpha_0,\dots,\alpha_J)\inℋ`$ let $`\delta_au=D_hu[a]`$. At fixed y this is the solution of $`iv_t+v_{xx}=A_uv`$ with $`(1-P)v(0)=a_\perp`$, (1−P)v continuous, $`Pv(t_j^+)=-\varepsilon\alpha_j`$ ($`0\le j\le J-1`$). Let $`\omega=\partial_\theta u`$ at fixed (y,h): it solves
```math
i\omega_t+\omega_{xx}=A_u\omega+q_\theta(u),\qquad\omega(0^+)=0,\ (1-P)\omega\text{ continuous},\ P\omega(t_j^+)=0.\qquad(3.5)
```
For Y ∈ 𝒴 let $`\Psi_Y=\sum_{j=1}^J\langle C_j,Y_j\rangle`$, and let Z<sub>Y</sub> be as in Section 0 (for $`u=u^\theta[y,h]`$).

**Lemma 4.** *For a, b ∈ ℋ, Y ∈ 𝒴, with $`𝖳_\theta(u)[a_1,a_2,a_3]=\int D^3F_\theta(\Pi_\theta u)[\Pi_\theta a_1,\Pi_\theta a_2,\Pi_\theta a_3]dx`$:*
```math
D_a\Psi_Y=\langle ia_\perp,Z_Y(0)\rangle-\varepsilon\langle i\alpha_0,PZ_Y(0)\rangle+\varepsilon\sum_{j=1}^J\langle i\alpha_j,P(Z_Y(t_j^-)-Z_Y(t_j^+))\rangle,\qquad(3.6)
```
```math
\partial_\theta\Psi_Y=\int_0^T\langle q_\theta(u),Z_Y\rangle dt=\sum_{j=1}^J\langle P\omega(t_j^-),Y_j\rangle,\qquad(3.7)
```
```math
D_aD_b\Psi_Y=\int_0^T𝖳_\theta(u)[\delta_au,\delta_bu,Z_Y]dt,\qquad D_a\partial_\theta\Psi_Y=\int_0^T\Big\{D^2𝒬_\theta(u)[\delta_au,Z_Y]+𝖳_\theta(u)[\delta_au,\omega,Z_Y]\Big\}dt.\qquad(3.8)
```

*Proof.* Let v solve $`iv_t+v_{xx}=A_uv+g`$ between the times t<sub>j</sub> with (1−P)v continuous. As in the proof of Lemma 2 (c), $`\frac d{dt}\langle iv,Z_Y\rangle=\langle g,Z_Y\rangle`$. By (0.2)
```math
\langle iv(t_j^-),Z_Y(t_j^-)\rangle=\langle i(1-P)v(t_j),Z_Y(t_j^+)\rangle+\langle Pv(t_j^-),Y_j\rangle=\langle iv(t_j^+),Z_Y(t_j^+)\rangle-\langle iPv(t_j^+),Z_Y(t_j^+)\rangle+\langle Pv(t_j^-),Y_j\rangle
```
(for j = J put $`v(T^+)=(1-P)v(T)`$; recall $`Z_Y(T^+)=0`$). Summation over j gives
```math
\sum_{j=1}^J\langle Pv(t_j^-),Y_j\rangle=\langle iv(0^+),Z_Y(0)\rangle+\sum_{j=1}^{J-1}\langle iPv(t_j^+),Z_Y(t_j^+)\rangle+\int_0^T\langle g,Z_Y\rangle dt.\qquad(3.9)
```
For $`v=\delta_au`$, g = 0: $`D_a\Psi_Y=\sum_j\langle Pv(t_j^-)+\varepsilon\alpha_j,Y_j\rangle`$, and $`\varepsilon\langle\alpha_j,Y_j\rangle=\varepsilon\langle\alpha_j,-iPZ_Y(t_j^-)\rangle=\varepsilon\langle i\alpha_j,PZ_Y(t_j^-)\rangle`$; this is (3.6). For v = ω, $`g=q_\theta(u)`$ we get (3.7). The second derivatives of u solve the same linear equation with zero data, zero $`Pv(t_j^+)`$, and with $`g=\nabla_c𝖳_\theta(u)[\delta_au,\delta_bu,c]`$ or $`g=\nabla_c\{D^2𝒬_\theta(u)[\delta_au,c]+𝖳_\theta(u)[\delta_au,\omega,c]\}`$, because h enters the data linearly; this is (3.8). □

**The vector field.** Let $`ℒ:ℋ\to𝒴`$, $`ℒa=(D_aC_j)_j`$, $`\langleℒa,Y\rangle=D_a\Psi_Y`$. By (3.6)
```math
\|ℒ^*Y\|^2=\|P_cZ_Y(0)\|^2+\varepsilon^2\|PZ_Y(0)\|^2+\varepsilon^2\sum_{j=1}^J\|P(Z_Y(t_j^-)-Z_Y(t_j^+))\|^2 .\qquad(3.10)
```
Let $`𝒢:=ℒℒ^*`$. For θ = Θ the condition (N\*)$`_{\Theta,L,\sigma}`$ is the statement $`𝒢\ge\Theta^{-2\sigma}`$ for the solution u. (For θ > Θ the numbers $`N,K,J,\varepsilon`$ in 𝒢 are still those of Θ.) Where 𝒢 is invertible let
```math
\varkappa=-ℒ^*𝒢^{-1}\partial_\theta C\inℋ,\qquad\partial_\theta C=(\partial_\theta C_j)_j=(P\omega(t_j^-))_j .\qquad(3.11)
```
Then $`ℒ\varkappa=-\partial_\theta C`$, i.e. (3.2). Let $`ℳ=𝒢^{-1}ℒ:ℋ\to𝒴`$, $`𝒫=ℒ^*𝒢^{-1}ℒ`$ (an orthogonal projection), $`Y^*=𝒢^{-1}\partial_\theta C`$, and let (q) be an orthonormal basis of ℋ. Differentiating $`\langle q,\varkappa\rangle=-\langleℒq,𝒢^{-1}\partial_\theta C\rangle`$ in the direction q and using $`ℒ^*Y^*=-\varkappa`$, $`ℒ^*ℳq=𝒫q`$, $`\langle(D_qℒ)b,Y\rangle=D_qD_b\Psi_Y`$ we get
```math
\mathrm{div}_h\varkappa=-\sum_q\Big\{D_qD_{(1-𝒫)q}\Psi_{Y^*}+D_qD_\varkappa\Psi_{ℳq}+D_q\partial_\theta\Psi_{ℳq}\Big\}.\qquad(3.12)
```
(In detail: $`D_q\langle q,\varkappa\rangle=-\langle(D_qℒ)q,Y^*\rangle+\langleℒq,𝒢^{-1}[(D_qℒ)ℒ^*+ℒ(D_qℒ)^*]Y^*\rangle-\langleℳq,D_q\partial_\theta C\rangle`$; the second term is $`-\langle(D_qℒ)\varkappa,ℳq\rangle+\langle(D_qℒ)𝒫q,Y^*\rangle`$. In $`D_qD_b\Psi_Y`$ the vectors b, Y are kept fixed.)

Let $`𝒟(t):ℋ\to L^2(𝕋_L)`$, $`a\mapsto\delta_au(t)`$, and $`𝒵(t):𝒴\to L^2(𝕋_L)`$, $`Y\mapsto Z_Y(t)`$. By (3.8), (3.12) is a sum of traces over ℋ of products of 𝒟<sup>\*</sup>, a multiplication-type operator, and 𝒟 or 𝒵ℳ. This is estimated in the next section.

---

## 4. The cost

We keep the set-up of Section 3. Fix $`\theta\in[\Theta,2\Theta]`$ and (y,h) such that the constraints hold and, with $`u=u^\theta[y,h]`$ (a solution of $`(\mathrm S_\theta)`$),

* (H1) u(t) satisfies (T1) to (T3) with 2θ<sup>κ</sup> in place of θ<sup>κ</sup> for all $`t\in[0,T]`$, where (T2) is needed only for λ ≤ Θ/8; u(0) satisfies (T4) with 2θ<sup>κ</sup> in place of θ<sup>κ</sup> (this is used only in 4.4); and $`\|\xi_j\|\le6\Theta^\kappa(LN)^{1/2}`$ for all j;
* (H2) $`𝒢=ℒℒ^*\ge\frac14\Theta^{-2\sigma}`$.

We write X ≲ Y for $`X\le C\,\Theta^{C_p\sigma}\,Y`$, where C<sub>p</sub> depends on p only, and
```math
\Delta:=L\,\Theta^{-2-\frac18}+L^{1/2}\,\Theta^{-2}.
```

**Proposition 5.** *For large Θ: under (H1), (H2), |𝔇| ≲ Δ, $`\ \|\varkappa\|+\|\partial_\theta C\|\lesssim L^{-1/2}\Delta`$, $`\ \|(\partial_\theta+D_\varkappa)𝒢\|\lesssim\Theta^{-2}+L^{-1/2}\Delta`$.*

The proof takes the whole section.

### 4.1. An averaging lemma

Let E be a finite-dimensional real Hilbert space with an orthonormal basis (q). A *field* is either a bounded function G(t,x), with $`\|G\|_\sharp=\|G(t)\|_{L^\infty}`$, or a family of real-linear maps $`E\to L^2(𝕋_L)`$, $`q\mapsto G_q(t)`$, with $`\|G\|_\sharp=\|G(t)\|_{HS}=(\sum_q\|G_q(t)\|^2)^{1/2}`$. If exactly one of the fields G, a, b is a bounded function, then $`|\sum_q\int G_qa_qb_q^\bullet dx|\le\|G\|_\sharp\|a\|_\sharp\|b\|_\sharp`$, where $`b^\bullet\in\{b,\bar b\}`$ and the bounded function does not depend on q.

**Lemma 6.** *Let θ be large, let a, b have only frequencies $`\frac\theta{100p}\le|k|\le2\theta`$, let $`\alpha=ia_t+a_{xx}`$, $`\beta=ib_t+b_{xx}`$ on the interval $`I\subset[0,T]`$, and let exactly one of the fields G, a, b be a bounded function.*

*(a) If G has only frequencies $`\theta^{-1/3}\le|k|\le\theta^{1/2}`$, then*
```math
\Big|\int_I\sum_q\int G_qa_q\overline{b_q}\,dxdt\Big|\le C\theta^{-2/3}\Big\{\sup_I\|G\|_\sharp\|a\|_\sharp\|b\|_\sharp+\int_I\big(\|G_t\|_\sharp\|a\|_\sharp\|b\|_\sharp+\|G\|_\sharp\|\alpha\|_\sharp\|b\|_\sharp+\|G\|_\sharp\|a\|_\sharp\|\beta\|_\sharp\big)dt\Big\}.
```
*(b) If G has only frequencies $`|k|\le\theta^{1/2}`$, the same bound (even with θ<sup>−2</sup>) holds for $`\int_I\sum_q\int G_qa_qb_q\,dxdt`$ and $`\int_I\sum_q\int G_q\overline{a_q}\,\overline{b_q}\,dxdt`$.*

*Proof.* (a) As $`\theta^{1/2}<\frac\theta{100p}`$, only frequencies k of a and k′ of b with the same sign interact; let both be positive. (For negative frequencies $`𝖬`$ is replaced by $`-𝖬`$. The fields a, b are split into their parts with positive and negative frequencies by a smooth multiplier; it is bounded on L<sup>∞</sup>, too, since all frequencies satisfy $`\frac\theta{100p}\le|k|\le2\theta`$.) Put $`𝖬(G,a,b)=\int_0^\infty\sum_q\int(\partial_x^{-1}G_q)(e^{-\varsigma|D|}a_q)\overline{(e^{-\varsigma|D|}b_q)}dxd\varsigma`$. For $`G=e^{i\eta x}`$, $`a=e^{ikx}`$, $`b=e^{ik'x}`$, $`\eta=k'-k`$, the ratio of $`𝖬(G,a,b)`$ and $`\int Ga\bar b`$ is $`\frac1{i\eta(k+k')}`$. Since $`a_t=ia_{xx}-i\alpha`$, $`\bar b_t=-i\bar b_{xx}+i\bar\beta`$ and $`\frac{-i(k^2-k'^2)}{i\eta(k+k')}=1`$,
```math
\sum_q\int G_qa_q\overline{b_q}=\frac d{dt}𝖬(G,a,b)-𝖬(G_t,a,b)+i𝖬(G,\alpha,b)-i𝖬(G,a,\beta).
```
On frequencies in $`[\frac\theta{100p},2\theta]`$ the operator $`e^{-\varsigma|D|}`$ (restricted to positive frequencies) has norm $`\le Ce^{-c\varsigma\theta}`$ on L<sup>2</sup> and on L<sup>∞</sup>, and $`\partial_x^{-1}`$ has norm $`\le C\theta^{1/3}`$ on functions with frequencies $`\ge\theta^{-1/3}`$, in L<sup>2</sup> and in L<sup>∞</sup>. So $`|𝖬(G,a,b)|\le C\theta^{-1+\frac13}\|G\|_\sharp\|a\|_\sharp\|b\|_\sharp`$. (b) Use $`𝖬'(G,a,b)=\int_0^\infty\sum_q\int G_q(e^{-\varsigma D^2}a_q)(e^{-\varsigma D^2}b_q)dxd\varsigma`$; the multiplier is $`(k^2+k'^2)^{-1}`$ and $`\frac d{dt}`$ produces the factor $`-i(k^2+k'^2)`$. □

**The low part of the coefficient.** Let $`M=\theta^{1/4}`$ and $`𝖶=V_\theta(w_{\le M})`$, $`𝖶'=U_\theta(w_{\le M})`$; these functions have only frequencies ≤ 2pM. By (T3), (1.14), (1.16)
```math
V_\theta(w)-V_0=𝖶_c+𝖶_r,\quad𝖶_c=(1-P_{\le\theta^{-1/3}})𝖶,\quad\|𝖶_r\|_\infty\lesssim\theta^{-1/8}+L^{-1/2},\quad\|\partial_t𝖶\|_\infty+\|\partial_t𝖶'\|_\infty\lesssim M^{3/2}=\theta^{3/8}.\qquad(4.1)
```

### 4.2. Bounds for the variation fields

By Lemma 2 (b), (d), for $`0\le s\le\frac12-\kappa`$: $`\|\delta_au(t)\|_{H^s}\lesssim\|a\|`$ and $`\|Z_Y(t)\|_{H^s}\lesssim\|Y\|`$. ($`\|a_\perp\|_{H^s}\le CK^s\|a_\perp\|`$, and the prescribed values of the observed modes are −εα<sub>j</sub> and iY<sub>j</sub>.) The fields $`\delta_au,Z_Y`$ have only frequencies ≤ θ. So in the operator norm, for all dyadic λ and all t,
```math
\|P_\lambda𝒟(t)\|+\|P_\lambda𝒵(t)\|\lesssim\lambda^{-\frac12+\kappa},\qquad\|ℒ\|+\|𝒢^{-1}\|+\|ℳ\|\lesssim1,\qquad(4.2)
```
and by (3.4) the Hilbert-Schmidt norms are at most $`C\Theta^\sigma L^{1/2}`$ times the operator norms. Moreover, since point evaluation on functions with frequencies ≤ 2λ has the norm $`C\lambda^{1/2}`$ in L<sup>2</sup>, for every operator $`𝖡`$ on ℋ with $`\|𝖡\|\lesssim1`$
```math
\sup_x\Big(\sum_q|\Pi_\theta\delta_{𝖡q}u(t,x)|^2\Big)^{1/2}+\sup_x\Big(\sum_q|\Pi_\theta Z_{ℳ𝖡q}(t,x)|^2\Big)^{1/2}\lesssim\sum_{\lambda\le2\theta}\lambda^{\frac12}\lambda^{-\frac12+\kappa}\lesssim1 .\qquad(4.3)
```
In the same way $`\|\Pi_\theta\delta_au\|_\infty\lesssim\|a\|`$, $`\|\Pi_\theta Z_Y\|_\infty\lesssim\|Y\|`$.

Let $`a_q=\Pi_\theta\delta_qu`$, $`b_q=\Pi_\theta Z_{ℳq}`$, $`a'_q=\Pi'_\theta\delta_qu`$, $`b_q'=\Pi_\theta'Z_{ℳq}`$ (fields over E = ℋ) and split
```math
a=a_{lo}+a_{mi}+a_{hi},\qquad a_{lo}=P_{\le M}a,\quad a_{hi}=(1-P_{\le\theta/(100p)})a,
```
and b in the same way. Then
```math
\|a\|_\sharp\lesssim L^{\frac12},\quad\|a_{mi}\|_\sharp\lesssim L^{\frac12}M^{-\frac12}=L^{\frac12}\theta^{-\frac18},\quad\|a_{hi}\|_\sharp\lesssim L^{\frac12}\theta^{-\frac12},\quad\|a'\|_\sharp\lesssim L^{\frac12}\theta^{-\frac32},\qquad(4.4)
```
and the same for b. For the right sides of the equations: $`A_u\delta_qu=V_0(1-\Pi_\theta^2)\delta_qu+\Pi_\theta(V_\theta a_q+U_\theta\overline{a_q})`$, and a product has a high frequency only if one of the factors has one. So by (1.13), (4.4), on each interval $`(t_{j-1},t_j)`$
```math
\|(i\partial_t+\partial_x^2)a_{hi}\|_\sharp\lesssim L^{\frac12}\theta^{-\frac12},\quad\|(i\partial_t+\partial_x^2)a'\|_\sharp\lesssim L^{\frac12}\theta^{-\frac32},\quad\|\partial_ta_{lo}\|_\sharp\lesssim L^{\frac12}M^2=L^{\frac12}\theta^{\frac12},\qquad(4.5)
```
and the same for b. The high fields $`a_{hi},a',b_{hi},b'`$ are continuous on [0,T], while $`a_{lo},b_{lo}`$ jump at the times t<sub>j</sub>. Finally, for the bounded functions w′ and w<sub>h</sub> (from (1.15)),
```math
\|w'\|_\infty+\|(i\partial_t+\partial_x^2)w'\|_\infty\lesssim\theta^{-\frac32},\qquad\|w_h\|_\infty+\|(i\partial_t+\partial_x^2)w_h\|_\infty\lesssim\theta^{-\frac12},\qquad(4.6)
```
since $`(i\partial_t+\partial_x^2)u=V_0(1-\Pi_\theta^2)u+\Pi_\theta f_\theta(w)`$ and by (1.13).

### 4.3. The field ω

**Lemma 7.** *$`\omega=\omega^0+\omega^1`$, where ω<sup>0</sup> has only frequencies in $`[\frac\theta{100},2\theta]`$, and for all t*
```math
\|\omega^0(t)\|\lesssim\Theta^{1/2}L^{-1/2}\Delta,\qquad\|\omega^1(t)\|_{H^{-1/2+\kappa}}\lesssim L^{-1/2}\Delta.\qquad(4.7)
```
*In particular $`\|P\omega(t)\|\lesssim L^{-1/2}\Delta`$, $`\|\partial_\theta C\|\lesssim L^{-1/2}\Delta`$ and $`\|\varkappa\|\lesssim L^{-1/2}\Delta`$.*

*Proof.* Let $`q^{lo}=P_{\le\theta/100}q_\theta(u)`$, $`q^{hi}=q_\theta(u)-q^{lo}`$ and $`\omega^0(t)=-i\int_0^te^{i(t-t')\partial_x^2}q^{hi}(t')dt'`$.

*Bound of ω<sup>0</sup>.* By duality $`\|\omega^0(t)\|=\sup|\int_0^t\langle q^{hi},b\rangle dt'|`$ over the solutions b of $`ib_t+b_{xx}=0`$ with ‖b‖ ≤ 1 and frequencies in $`[\frac\theta{100},2\theta]`$. By (1.2), (1.14) and (1.15) (with R = f<sub>θ</sub>; $`\Pi'_\theta=\Pi'_\theta P_{\rm hi}`$), and since $`\|e_\theta\partial_{\bar z}V_\theta\|_\infty\lesssim\theta^{-2}`$ (this term is contained in the error term), we have, writing again b for $`(1-P_{\le\theta/100})b`$ on the right side (it solves the same equation),
```math
\langle q^{hi},b\rangle=\langle(V_\theta-V_0)w'+𝖶'\overline{w'},\Pi_\theta b\rangle+\langle(V_\theta-V_0)w_h+𝖶'\overline{w_h},\Pi'_\theta b\rangle+O_\lesssim(L^{1/2}\theta^{-3/2}M^{-1/2})
```
(in the second bracket (1.15) gives $`𝖶w_h-V_0w_h`$, and $`\|(V_\theta-𝖶)w_h\|_\infty\lesssim M^{-1/2}\theta^{-1/2}`$). Insert $`V_\theta-V_0=𝖶_c+𝖶_r`$. The terms with $`𝖶_r`$ are $`\lesssim(\theta^{-1/8}+L^{-1/2})L^{1/2}\theta^{-3/2}`$. The terms with $`𝖶_c`$ are estimated by Lemma 6 (a) and those with $`𝖶'`$ by Lemma 6 (b) (E = ℝ; $`\|w'\|\le CL^{1/2}\|w'\|_\infty`$): they are $`\lesssim\theta^{-2/3}(1+\theta^{3/8})L^{1/2}\theta^{-3/2}`$. So $`\|\omega^0\|\lesssim(\theta^{-1/8}+L^{-1/2})L^{1/2}\theta^{-3/2}=\Theta^{1/2}L^{-1/2}\Delta`$ up to a constant.

*Bound of ω<sup>1</sup>.* As $`P\omega^0=0`$, $`\omega^1=\omega-\omega^0`$ solves $`i\omega^1_t+\omega^1_{xx}=A_u\omega^1+A_u\omega^0+q^{lo}`$ with zero data and $`P\omega^1(t_j^+)=0`$. Let $`s=\frac12-\kappa`$. By (2.1) and duality multiplication by $`V_\theta,U_\theta`$ is bounded in H<sup>−s</sup> with a norm ≲ 1, so $`\|A_u\omega^0\|_{H^{-s}}\lesssim\|\omega^0\|_{H^{-s}}\le C\theta^{-1/2+\kappa}\|\omega^0\|`$. By (1.3) and (T2) (only $`\lambda\le\frac\theta{25}<\frac\Theta8`$ occurs) $`\|P_\lambda q^{lo}\|\lesssim L^{1/2}\theta^{-5/2}\lambda^{1/2}`$, so $`\|q^{lo}\|_{H^{-s}}\lesssim L^{1/2}\theta^{-5/2}`$. Lemma 2 (c) gives (4.7). Finally $`\|P\omega\|=\|P\omega^1\|\le CN\|\omega^1\|_{H^{-s}}`$, $`\partial_\theta C=(P\omega(t_j^-))_j`$, J ≲ 1, and $`\|\varkappa\|\le\|ℒ\|\|𝒢^{-1}\|\|\partial_\theta C\|`$. □

### 4.4. The terms of the cost without ∂<sub>θ</sub> Ψ

* $`|\partial_\theta\log\tilde\rho_\theta|=|𝒬_\theta(u(0))-𝔼𝒬_\theta|\lesssim L^{1/2}\theta^{-5/2}\le\Delta`$ by (T4), because at fixed (y,h) the point u(0) is fixed.
* $`\nabla\log\rho_\theta(u)=-(1+D^2)u-V_0(1-\Pi_\theta^2)u-\Pi_\theta f_\theta(\Pi_\theta u)`$. The component of $`\nabla_h\log\tilde\rho_\theta`$ in ℋ is $`(P_c\nabla\log\rho_\theta(u(0)),-\varepsilon P\nabla\log\rho_\theta(u(0))-\xi_0,-\xi_1,\dots,-\xi_J)`$, and its norm is $`\lesssim L^{1/2}`$ by (H1). So $`|\varkappa\cdot\nabla_h\log\tilde\rho_\theta|\lesssim L^{1/2}\|\varkappa\|\lesssim\Delta`$.
* By (3.8), (4.3) (with $`𝖡=1-𝒫`$ and $`𝖡=1`$) and $`\|D^3F_\theta(w)\|_\infty\lesssim1`$

  $`\displaystyle \Big|\sum_qD_qD_{(1-𝒫)q}\Psi_{Y^*}\Big|\lesssim\int_0^T\!\!\int|\Pi_\theta Z_{Y^*}|dxdt\lesssim L^{1/2}\sup_t\|Z_{Y^*}(t)\|\lesssim L^{1/2}\|Y^*\|\lesssim L^{1/2}\|\partial_\theta C\|\lesssim\Delta,`$

  $`\displaystyle \Big|\sum_qD_qD_\varkappa\Psi_{ℳq}\Big|\lesssim\int_0^T\!\!\int|\Pi_\theta\delta_\varkappa u|dxdt\lesssim L^{1/2}\|\varkappa\|\lesssim\Delta.`$

### 4.5. The term $`\sum_qD_q\partial_\theta\Psi_{ℳq}`$

By (3.8) it is $`\int_0^T\{\mathrm I+\mathrm{II}+\mathrm{III}\}dt`$, where $`\mathrm I`$ and II are the sums over q of the first and of the second line of (1.4) (the terms with Π′ on a variation field, and the terms with Γ<sub>R</sub>), for $`a=\delta_qu`$, $`b=Z_{ℳq}`$, and $`\mathrm{III}=\sum_q𝖳_\theta(u)[\delta_qu,\omega,Z_{ℳq}]`$.

**(I)** By symmetry consider $`\sum_q\int[(V_\theta-V_0)a_q+U_\theta\overline{a_q}]\,\overline{b_q'}\,dx`$.

*Part a<sub>hi</sub>.* Write $`V_\theta-V_0=𝖶_c+𝖶_r`$, $`U_\theta=𝖶'+O_\lesssim(M^{-1/2})`$. The terms with $`𝖶_r`$ and with the error of U<sub>θ</sub> are $`\lesssim(\theta^{-1/8}+L^{-1/2})\|a_{hi}\|_\sharp\|b'\|_\sharp\lesssim(\theta^{-1/8}+L^{-1/2})L\theta^{-2}\lesssim\Delta`$. The time integrals of the terms with $`𝖶_c`$ and $`𝖶'`$ are, by Lemma 6 and (4.1), (4.4), (4.5), $`\lesssim\theta^{-2/3}(1+\theta^{3/8})L\theta^{-2}\lesssim\Delta`$.

*Part $`a_{lo}+a_{mi}`$.* These fields have only frequencies $`\le\frac\theta{50p}`$, and b′ has only frequencies $`\ge\frac\theta2`$. So $`V_\theta-V_0`$ can be replaced by $`P_{\rm hi}V_\theta`$, and U<sub>θ</sub> by $`P_{\rm hi}U_\theta`$; $`\|P_{\rm hi}V_\theta\|_\infty\lesssim\theta^{-1/2}`$ by (1.13). The part with a<sub>mi</sub> is $`\lesssim\theta^{-1/2}\cdot L^{1/2}\theta^{-1/8}\cdot L^{1/2}\theta^{-3/2}\le\Delta`$. For a<sub>lo</sub> use (1.15) with R = V<sub>θ</sub> and R = U<sub>θ</sub>. The error is $`\lesssim M^{-1/2}\theta^{-1/2}\cdot L^{1/2}\cdot L^{1/2}\theta^{-3/2}\le\Delta`$. In the main terms P<sub>hi</sub> can be omitted again. They are
```math
\sum_q\int G_q\,w_h^\bullet\,\overline{b'_q}\,dx,\qquad G_q=R(w_{\le M})\,a_{lo,q}^\bullet,\quad R\inℛ_\theta,\ \ \bullet\in\{\text{identity, conjugation}\}.\qquad(4.8)
```
G has only frequencies $`\le4pM<\theta^{1/2}`$ and $`\|G\|_\sharp\lesssim L^{1/2}`$. *Its part with frequencies $`\lesssim\theta^{-1/3}`$ is small in the Hilbert-Schmidt norm because of its rank:* the map $`q\mapsto P_{\le\theta^{-1/3}}G_q`$ has operator norm ≲ 1 and rank $`\le C(L\theta^{-1/3}+1)`$, so
```math
\|P_{\le\theta^{-1/3}}G\|_\sharp\lesssim L^{1/2}\theta^{-1/6}+1.\qquad(4.9)
```
So this part contributes $`\lesssim(L^{1/2}\theta^{-1/6}+1)\,\theta^{-1/2}\,L^{1/2}\theta^{-3/2}\lesssim\Delta`$. For $`(1-P_{\le\theta^{-1/3}})G`$ we use Lemma 6 on each of the J intervals $`(t_{j-1},t_j)`$, with the bounded function w<sub>h</sub>; by (4.1), (4.5) $`\|G_t\|_\sharp\lesssim L^{1/2}\theta^{1/2}`$. The result is $`\lesssim\theta^{-2/3}(J+\theta^{1/2})L^{1/2}\cdot\theta^{-1/2}\cdot L^{1/2}\theta^{-3/2}\lesssim L\theta^{-2-\frac16}\le\Delta`$.

**(II)** We have to bound the time integral of $`\sum_q\int\Gamma_R(u)\,a_q^\bullet b_q^\bullet dx`$, $`R\inℛ_\theta`$.

*Both factors from $`\{lo,mi\}`$.* Decompose $`a_{lo}+a_{mi}=\sum_\lambda a_\lambda`$, $`b_{lo}+b_{mi}=\sum_{\lambda'}b_{\lambda'}`$ into dyadic pieces; all frequencies are $`\le\frac\theta{50p}`$. In the term (λ,λ′) only the frequencies $`\lesssim\lambda_*=\max(\lambda,\lambda')`$ of Γ<sub>R</sub>(u) contribute, and all of them are $`\le\frac\theta{25p}\le\frac{2\Theta}{75}`$, so by (T2), (4.2) it is $`\lesssim\theta^{-5/2}\lambda_*^{1/2}\cdot L\lambda^{-\frac12+\kappa}\lambda'^{-\frac12+\kappa}\lesssim L\theta^{-5/2}`$. The sum over λ, λ′ is ≲ Δ.

*One factor is high,* say b<sub>hi</sub>. The part $`-e_\theta\partial_zR(w)`$ of Γ<sub>R</sub> contributes $`\lesssim\theta^{-2}\cdot L\theta^{-1/2}`$. In $`R(w)\overline{w'}`$, by (4.6), the fields $`a_{mi},a_{hi}`$ contribute $`\lesssim\theta^{-3/2}\cdot L^{1/2}\theta^{-1/8}\cdot L^{1/2}\theta^{-1/2}\le\Delta`$, and so does the replacement of R(w) by $`R(w_{\le M})`$ in the part with a<sub>lo</sub>. The remaining terms $`\sum_q\int G_q\overline{w'}b_{hi,q}^\bullet dx`$, $`G_q=R(w_{\le M})a_{lo,q}^\bullet`$, are treated as (4.8): the part of G with frequencies $`\lesssim\theta^{-1/3}`$ gives $`\lesssim(L^{1/2}\theta^{-1/6}+1)\theta^{-3/2}L^{1/2}\theta^{-1/2}\lesssim\Delta`$, and the rest is estimated by Lemma 6 on each interval $`(t_{j-1},t_j)`$.

**(III)** With $`w=\Pi_\theta u`$, III is a sum of terms $`\int(\Pi_\theta\omega)^\bullet k\,dx`$, $`k=R(w)k_0`$, $`k_0=\sum_qa_q^\bullet b_q^\bullet`$, $`R\inℛ_\theta`$. By (4.3) $`\|k_0\|_\infty\lesssim1`$. For dyadic λ
```math
\|P_\lambda k\|\lesssim L^{1/2}\lambda^{-\frac12+\kappa}.\qquad(4.10)
```
Indeed, a product has a frequency ≈ λ only if one factor has a frequency ≥ cλ; for R(w) use (1.13) and $`\|k_0\|\lesssim L^{1/2}`$; for k<sub>0</sub> this forces a frequency ≥ cλ in a<sub>q</sub> or b<sub>q</sub>, and e.g. $`\|\sum_q(1-P_{\le c\lambda})a_q\cdot b_q\|\le\|(1-P_{\le c\lambda})a\|_\sharp\sup_x(\sum_q|b_q|^2)^{1/2}\lesssim L^{1/2}\lambda^{-\frac12+\kappa}`$. By (4.7) and (4.10)
```math
|\mathrm{III}|\lesssim\sum_\lambda\|P_\lambda\omega^1\|\,\lambda^{-\frac12+\kappa}L^{1/2}+\|\omega^0\|\,\theta^{-\frac12+\kappa}L^{1/2}\lesssim\Delta\sum_{\lambda\le2\theta}1+\Delta\lesssim\Delta .
```
With 4.4 and (3.12) this proves |𝔇| ≲ Δ.

### 4.6. The derivative of 𝒢

$`(\partial_\theta+D_\varkappa)𝒢=ℒ_1ℒ^*+ℒℒ_1^*`$ with $`\langleℒ_1a,Y\rangle=D_a\partial_\theta\Psi_Y+D_aD_\varkappa\Psi_Y`$. Let $`\|a\|=\|Y\|=1`$. We estimate as in 4.5, but without the sum over q and without Lemma 6: with $`\|\delta_au\|_{H^s}+\|Z_Y\|_{H^s}\lesssim1`$ all terms of $`D^2𝒬_\theta(u)[\delta_au,Z_Y]`$ are ≲ θ<sup>−2</sup>. ((I): $`\|V_\theta-V_0\|_\infty\|a_{hi}\|\|b'\|+\|P_{\rm hi}V_\theta\|_\infty\|a\|\|b'\|\lesssim\theta^{-2}`$. (II): $`\theta^{-5/2}`$ for the low factors, and $`\|\Gamma_R\|_\infty\|a\|\|b_{hi}\|\lesssim\theta^{-3/2}\theta^{-1/2}`$ if one factor is high.) As $`\|\Pi_\theta\delta_au\|_\infty+\|\Pi_\theta Z_Y\|_\infty\lesssim1`$, (4.10) holds for $`k=R(w)(\Pi_\theta\delta_au)^\bullet(\Pi_\theta Z_Y)^\bullet`$ without the factor $`L^{1/2}`$, so the terms with ω and with δ<sub>ϰ</sub> u are $`\lesssim L^{-1/2}\Delta`$. Together $`\|ℒ_1\|\lesssim\Theta^{-2}+L^{-1/2}\Delta`$. This completes the proof of Proposition 5. □

---

## 5. One block

Let $`u^{\theta,L}`$ be the solution of $`(\mathrm S_\theta)`$ on 𝕋<sub>L</sub> with $`\mathrm{Law}(u(0))=\mu_{\theta,L}`$, on the time interval [0,T]. d<sub>BL</sub> is the bounded Lipschitz distance of two laws on a space of continuous functions with the supremum norm: the supremum of $`|𝔼G(u)-𝔼G(\tilde u)|`$ over all G with |G| ≤ 1 and Lipschitz constant ≤ 1.

**Proposition 8.** *There is σ<sub>p</sub> > 0 such that for σ ≤ σ<sub>p</sub>, $`\Theta\ge\Theta_1(p,T,\sigma)`$ and* $`1\le L\le\Theta^{1+\frac1{64}}`$
```math
d_{BL}\big(\mathrm{Law}(u^{\Theta,L}),\mathrm{Law}(u^{2\Theta,L})\big)\le2\,ℙ\big(\text{(N*)}_{\Theta,L,\sigma}\text{ fails for }u^{\Theta,L}\big)+\Theta^{-\nu/5}\qquad\text{on }C([0,T]\times𝕋_L).
```

*Proof.* *(a) Cut-off functions.* For $`\theta\in[\Theta,2\Theta]`$ and arbitrary (y,h) let $`u=u^\theta[y,h]`$ as in Section 3 and let $`𝔮=𝔮(\theta;y,h)`$ be the maximum of the following numbers: for all $`t\in[0,T]`$ (one-sided limits at t<sub>j</sub>) the left sides of (T1) (λ ≤ 4Θ), (T2) (λ ≤ Θ/8), (T3) at u(t), divided by the right sides; $`|𝒬_\theta(u(0^+))-𝔼𝒬_\theta|L^{-1/2}\theta^{5/2-\kappa}`$; and $`N^{-1/2}\Theta^{-\kappa}\|\xi_j\|_{L^\infty}`$, 0 ≤ j ≤ J. Let $`\phi_1(x)=1`$ for x ≤ 1, 2−x for 1 ≤ x ≤ 2, 0 for x ≥ 2, and $`\phi_2(x)=0`$ for $`x\le\frac14`$, 4x−1 for $`\frac14\le x\le\frac12`$, 1 for $`x\ge\frac12`$. Let
```math
\chi=\chi_1\chi_2,\qquad\chi_1=\phi_1(𝔮),\qquad\chi_2=\phi_2\big(\Theta^{2\sigma}\lambda_{\min}(𝒢)\big),
```
where $`𝒢=𝒢(\theta;y,h)=ℒℒ^*`$ is defined for all (θ; y,h) and is a smooth function of these variables. χ is Lipschitz, and on its support u(t<sup>±</sup>) and all ξ<sub>j</sub> are bounded, so $`(y_0,\dots,y_{J-1},h)`$ is bounded; ϰ from (3.11) is smooth in a neighbourhood of supp χ and satisfies (3.2) there. So Lemma 3 can be applied. On the constraint set and on supp χ the conditions (H1), (H2) hold.

*(b) Derivatives of the cut-offs.* We are on the constraint set and in supp χ. Along the vector field $`\partial_\theta+\varkappa\cdot\nabla_h`$ the function u has the derivative $`\omega+\delta_\varkappa u`$, which is bounded by a power of Θ (Lemma 7, (4.2)), and the numbers in the definition of 𝔮 are suprema of differentiable functions of θ, u(t), ξ<sub>j</sub>, whose derivatives are bounded by powers of Θ where 𝔮 ≤ 2. (So 𝔮 is locally Lipschitz, and the bounds for the derivatives of the cut-offs hold almost everywhere on the constraint set; this is enough in (3.3).) So $`|(\partial_\theta+\varkappa\cdot\nabla_h)\chi_1|\le C\Theta^{C_p}1_{𝔮\ge1}`$. By Proposition 5 $`|(\partial_\theta+\varkappa\cdot\nabla_h)\lambda_{\min}(𝒢)|\le\|(\partial_\theta+D_\varkappa)𝒢\|\lesssim\Theta^{-2}+L^{-1/2}\Delta\lesssim\Delta`$, so $`|(\partial_\theta+\varkappa\cdot\nabla_h)\chi_2|\lesssim\Delta`$. Under 𝐏<sub>θ</sub> the function $`u^\theta[y,h]`$ is $`u^{\theta,L}`$ (restricted to the modes ≤ 2Θ; (T1) holds for the restricted function with the same proof, because (1.5) holds for all linear functionals). By Lemma 1 and the Gaussian tails of ξ<sub>j</sub> ($`𝐄|\xi_j(x)|^2\le CN`$) $`𝐏_\theta(𝔮\ge1)\le C_B\Theta^{-B}`$ for all B.

*(c) The law of y.* Let g be measurable, |g| ≤ 1. By (3.3), Proposition 5 and (b)
```math
\big|𝐄_{2\Theta}[g(y)\chi]-𝐄_\Theta[g(y)\chi]\big|\le\Theta\big(C\Theta^{C_p\sigma}\Delta+C_B\Theta^{-B}\big)\le\tfrac14\Theta^{-1/16},\qquad(5.1)
```
because $`\Delta\le\Theta^{-1-\frac7{64}}+\Theta^{-\frac32+\frac1{128}}`$; here we choose σ<sub>p</sub> such that $`C_p\sigma_p\le\frac1{32}`$. On the constraint set at θ = Θ (N\*)$`_{\Theta,L,\sigma}`$ is the statement $`\lambda_{\min}(𝒢)\ge\Theta^{-2\sigma}`$. So
```math
𝐄_\Theta[1-\chi]\le𝐏_\Theta(𝔮>1)+𝐏_\Theta(\text{(N*)}_{\Theta,L,\sigma}\text{ fails}),
```
and by (5.1) with g = 1: $`𝐄_{2\Theta}[1-\chi]\le𝐄_\Theta[1-\chi]+\frac14\Theta^{-1/16}`$. (So (N\*) is needed only at the left end of the block.) Together, for all measurable |g| ≤ 1,
```math
|𝐄_{2\Theta}g(y)-𝐄_\Theta g(y)|\le2\,𝐏_\Theta(\text{(N*)}_{\Theta,L,\sigma}\text{ fails})+\Theta^{-1/16}.\qquad(5.2)
```

*(d) From y to the path.* Let ŷ(t) be the function which is affine in t on $`[t_{j-1},t_j]`$ with $`\hat y(t_j)=y_j`$. We claim that for $`\theta\in\{\Theta,2\Theta\}`$
```math
𝐏_\theta\big(\sup_{t,x}|u-\hat y|>\Theta^{-\nu/4}\big)\le C_B\Theta^{-B}.\qquad(5.3)
```
The sharp projection P has the norm $`\le C\log(2+LN)\le\Theta^\kappa`$ on $`L^\infty(𝕋_L)`$. The bound in (T1) holds, with λ<sup>κ</sup> in place of θ<sup>κ</sup>, also for all dyadic λ ≥ 4θ outside an event of probability $`C_B\Theta^{-B}`$ (same proof: (1.5) holds for all linear functionals, and the modes > θ evolve by a linear equation). So $`\|(1-P)u\|_\infty\le CN^{-1/2}\Theta^{3\kappa}`$; $`\|Pu_t\|_\infty\le CN^{3/2}\Theta^{C_p\kappa}`$ as in (1.16), so $`\|Pu(t)-Pu(t_j)\|_\infty\le CN^{-4+\frac32}\Theta^{C_p\kappa}`$ for $`|t-t_j|\le\tau`$; and $`\varepsilon\|\xi_j\|_\infty\le N^{-1/2}\Theta^\kappa`$. As N = Θ<sup>ν</sup> and $`\kappa=\nu/(10^4p)`$, (5.3) follows. For G as in the definition of d<sub>BL</sub>, $`|𝐄_\theta G(u)-𝐄_\theta G(\hat y)|\le\Theta^{-\nu/4}+C_B\Theta^{-B}`$, and G(ŷ) is a measurable function of y. With (5.2) this proves the proposition. □

---

## 6. The chain of comparisons and the end of the proof

In this section σ ≤ σ<sub>p</sub> is the number from the hypothesis of Theorem 1, $`L\in2^{ℕ}`$ is large and
```math
\theta_*=(2L)^{64/65},\qquad\theta_i=2^i\theta_*,\qquad I=\max\{i:\theta_i\le\exp((\log L)^3)\}.
```

### 6.1. Two lemmas on the measures

**Lemma 9.** *(a) $`\|\mu_{\theta,L}-\mu_L\|_{TV}\le CL^{1/2}\theta^{-3/2}`$ for $`1\le L\le\theta^2`$. (b) The laws of $`\varphi|_{[-L,L]}`$ under μ<sub>L</sub> and under μ<sub>2L</sub> have total variation distance $`\le Ce^{-cL}`$.*

*Proof.* (a) $`\partial_\theta\log(d\mu_{\theta,L}/dg_L)=-(𝒬_\theta-𝔼𝒬_\theta)`$, so by (1.12) the total variation distance of $`\mu_{\theta,L}`$ and $`\mu_{\theta',L}`$, θ < θ′, is $`\le\int_\theta^{\theta'}CL^{1/2}\vartheta^{-5/2}d\vartheta`$. For θ′ → ∞ the densities with respect to g<sub>L</sub> converge ($`F_{\theta'}\ge0`$, dominated convergence), so $`\mu_{\theta',L}\to\mu_L`$ in total variation. (b) Let $`𝖧`$ be the operator from the proof of Lemma 1 (d), E<sub>0</sub> its lowest eigenvalue with the positive normalised eigenfunction ψ<sub>0</sub>, and $`𝖪_t=e^{-t(𝖧-E_0)}`$. For $`L'\in\{L,2L\}`$ the density of the law of the path on [−L,L] under μ<sub>L′</sub> with respect to the law under μ (the stationary diffusion with generator given by $`𝖧`$) is $`c_{L'}\,𝖪_{2\pi L'-2L}(b,a)/(\psi_0(a)\psi_0(b))`$, $`a=\varphi(-L)`$, b = φ(L), with $`c_{L'}^{-1}=\mathrm{Tr}\,𝖪_{2\pi L'}`$. The law of (a,b) under μ has the density $`\psi_0(a)𝖪_{2L}(a,b)\psi_0(b)`$. So the total variation distance is at most $`\int\int|c_{L'}𝖪_{2\pi L'-2L}(b,a)-\psi_0(a)\psi_0(b)|\,𝖪_{2L}(a,b)dadb\le\|c_{L'}𝖪_{2\pi L'-2L}-\psi_0\otimes\psi_0\|_{HS}\|𝖪_{2L}\|_{HS}\le Ce^{-cL}`$ by the spectral gap. □

### 6.2. Start of the chain: from L to 2L at θ<sub>\*</sub>

**Lemma 10.** *For every A ≥ 1 and $`L\ge L_1(A)`$, with θ = θ<sub>\*</sub>: $`d_{BL}(\mathrm{Law}(u^{\theta,L}),\mathrm{Law}(u^{\theta,2L}))\le\theta^{-1/5}`$ on $`C([0,T]\times[-A,A])`$.*

*Proof.* By Lemma 9 the laws of the restrictions of the two initial data to [−L,L] have total variation distance $`\le CL^{1/2}\theta^{-3/2}+Ce^{-cL}\le\theta^{-1/2}`$. So there are $`u=u^{\theta,L}`$ and $`\tilde u=u^{\theta,2L}`$ on one probability space with $`u(0)=\tilde u(0)`$ on [−L,L] outside an event of probability $`\theta^{-1/2}`$. We consider u, ũ as periodic functions on ℝ; both solve $`(\mathrm S_\theta)`$ *with the same constants V<sub>0</sub> and s<sub>θ</sub>*. Let $`v=m(D/2\theta)(u-\tilde u)`$. As $`m(k/2\theta)=1`$ on $`\mathrm{supp}\,m(k/\theta)`$, $`\Pi_\theta(u-\tilde u)=\Pi_\theta v`$ and
```math
iv_t+v_{xx}=V_0(1-\Pi_\theta^2)v+\Pi_\theta\big(f_\theta(\Pi_\theta u)-f_\theta(\Pi_\theta\tilde u)\big),\qquad|f_\theta(\Pi_\theta u)-f_\theta(\Pi_\theta\tilde u)|\le C\theta^{C_p\kappa}|\Pi_\theta v|,
```
if (T1) holds for u and ũ at all times (probability $`\ge1-C_B\theta^{-B}`$). Let W = L/2 and let ϱ be a smooth function on ℝ which is comparable with $`\exp(-\min(|x|,W)/\theta)\langle x/W\rangle^{-2}`$ and satisfies $`|\varrho_x|\le\frac C\theta\varrho`$ (note W ≥ θ). Let k(x) be one of the kernels of Π<sub>θ</sub>, $`m(D/4\theta)`$, $`\theta^{-1}\partial_xm(D/4\theta)`$; $`|k(x)|\le C\theta e^{-c|\theta x|^{1/2}}`$. Since
```math
\varrho(x)\le C\varrho(x')\exp\big(\min(|x-x'|,W)/\theta\big)\langle(x-x')/W\rangle^2,\qquad W\le\theta^2,
```
$`\sup_{x'}\int|k(x-x')|\varrho(x)\varrho(x')^{-1}dx\le C`$, and so convolution with k is bounded in $`L^2(\varrho\,dx)`$ with a norm ≤ C. In particular $`\int\varrho|v_x|^2\le C\theta^2\int\varrho|v|^2`$ (as $`v=m(D/4\theta)v`$). Hence
```math
\frac d{dt}\int\varrho|v|^2\le2\int|\varrho_x||v||v_x|+C\theta^{C_p\kappa}\int\varrho|v|^2\le C\theta^{C_p\kappa}\int\varrho|v|^2 .
```
On $`|x|\le L/2`$ we have $`|v(0,x)|\le C\theta^\kappa e^{-c(\theta L)^{1/2}}`$, because $`u(0)=\tilde u(0)`$ on [−L,L] and $`\|u(0)\|_\infty+\|\tilde u(0)\|_\infty\le C\theta^\kappa`$ (by (T1) and its extension to all dyadic λ ≥ 4θ in part (d) of the proof of Proposition 8), and for $`|x|\ge L/2=W`$ $`\varrho(x)\le Ce^{-L/(2\theta)}\langle x/W\rangle^{-2}`$. So $`\int\varrho|v(0)|^2\le C\theta^3e^{-L/(2\theta)}`$ with $`L/\theta=\frac12\theta^{1/64}`$. As $`C_p\kappa<\frac1{100}`$, for all $`t\in[0,T]`$ $`\int\varrho|v(t)|^2\le\exp(-c\theta^{1/64})`$, and since ϱ ≥ c on |x| ≤ θ, $`v=m(D/4\theta)v`$ gives $`\sup_{|x|\le A}|v|\le\exp(-c\theta^{1/64})`$. Finally $`\|(1-m(D/2\theta))u\|_\infty+\|(1-m(D/2\theta))\tilde u\|_\infty\le C\theta^{-1/2+2\kappa}`$ as in part (d) of the proof of Proposition 8. □

### 6.3. End of the chain: from $`(\mathrm S_\theta)`$ to (NLS)

**Lemma 11.** *For $`L'\in\{L,2L\}`$, L large, and $`\frac12\exp((\log L)^3)\le\theta\le\exp((\log L)^3)`$: $`d_{BL}(\mathrm{Law}(u^{\theta,L'}),\mathrm{Law}(u_{L'}))\le L^{-1}`$ on $`C([0,T]\times𝕋_{L'})`$.*

*Proof.* We write L for L′. By Lemma 9 (a) there are $`u=u^{\theta,L}`$, $`\tilde u=u_L`$ on one probability space with $`u(0)=\tilde u(0)`$ outside an event of probability $`CL^{1/2}\theta^{-3/2}\le\theta^{-1}`$. Let $`v=u-\tilde u`$; then $`iv_t+v_{xx}=E+f(u)-f(\tilde u)`$ with
```math
E=V_0(1-\Pi_\theta^2)u-(1-\Pi_\theta)f_\theta(w)+\big(f_\theta(w)-f(w)\big)+\big(f(w)-f(u)\big),\qquad\|E\|_\infty\le C\theta^{-\frac12+C_p\kappa}
```
with probability $`\ge1-C_B\theta^{-B}`$, by (1.13), $`s_\theta\le C\theta^{-1}`$ and the bound of the high modes of u. By (Q1), (Q2) of `RESULT.md` (with R = 4L and $`\lambda=C\log L`$) $`\|\tilde u\|_\infty\le C(\log L)^{\frac2{p+3}}`$ and $`\|\tilde u(t)\|_{C^{1/4}}\le C(\log L)^{1/2}`$ on [0,T] with probability $`\ge1-CL^{-10}`$, and $`\|u(t)\|_{C^{1/4}}\le C\theta^{2\kappa}`$ by (T1). As long as $`\|v\|_\infty\le1`$,
```math
\frac d{dt}\|v\|^2\le2\|E\|\|v\|+C(1+\|\tilde u\|_\infty)^{p-1}\|v\|^2,
```
so $`\|v(t)\|\le CL^{1/2}\theta^{-\frac12+C_p\kappa}\exp\big(C(\log L)^{\frac{2(p-1)}{p+3}}\big)\le\theta^{-1/4}`$, since $`\frac{2(p-1)}{p+3}<2`$ and $`\log\theta\ge\frac12(\log L)^3`$. If $`|v(t,x_0)|=𝗆\le1`$ and $`𝗁=\|v(t)\|_{C^{1/4}}+1`$, then $`|v(t)|\ge\frac{𝗆}2`$ on an interval of length $`(𝗆/2𝗁)^4`$, so $`𝗆^6\le C𝗁^4\|v(t)\|^2`$. Therefore $`\|v\|_\infty\le C\theta^{2\kappa}\theta^{-1/12}\le\theta^{-1/20}`$, and by continuity in t the condition $`\|v\|_\infty\le1`$ holds up to the time T. □

### 6.4. Conclusion

Let $`L'\in\{L,2L\}`$ and 0 ≤ i < I. Then $`L'\le2L=\theta_*^{1+\frac1{64}}\le\theta_i^{1+\frac1{64}}`$ and $`(\log\theta_i)^{1/3}\le\log L\le\log L'`$, so (0.3) holds for $`(\theta_i,L')`$ if L is large, and Proposition 8 can be applied to the block $`[\theta_i,2\theta_i]`$. The sum over 0 ≤ i < I gives
```math
d_{BL}\big(\mathrm{Law}(u^{\theta_*,L'}),\mathrm{Law}(u^{\theta_I,L'})\big)\le\sum_{i\ge0}\Big\{2(\log\theta_*+i\log2)^{-4}+(2^i\theta_*)^{-\nu/5}\Big\}\le C(\log L)^{-3}.
```
With Lemma 10 (for θ<sub>\*</sub>) and Lemma 11 (for θ<sub>I</sub>) we get for every A ≥ 1 and all $`L\in2^{ℕ}`$, $`L\ge L_1(A)`$,
```math
d_{BL}\big(\mathrm{Law}(u_L),\mathrm{Law}(u_{2L})\big)\le C(\log L)^{-3}\qquad\text{on }C([0,T]\times[-A,A]).\qquad(6.1)
```
For L = 2<sup>k</sup> the right side is $`\le Ck^{-3}`$, which is summable. d<sub>BL</sub> is a complete metric for the weak convergence of probability measures on the separable Banach space $`C([0,T]\times[-A,A])`$. So the laws of u<sub>L</sub> converge weakly on $`C([0,T]\times[-A,A])`$ for every A. Hence they are tight on $`C([0,T]\timesℝ)`$, all limit points have the same restrictions to the sets $`[0,T]\times[-A,A]`$, and the laws converge weakly on $`C([0,T]\timesℝ)`$. Let u have the limit law. For $`\eta\in C_c^\infty((0,T)\timesℝ)`$ the functional $`\Phi_\eta(u)=\int\int\{u(-i\eta_t+\eta_{xx})-|u|^{p-1}u\,\eta\}dxdt`$ is continuous on $`C([0,T]\timesℝ)`$, and $`\Phi_\eta(u_L)=0`$ for large L. So $`\Phi_\eta(u)=0`$ almost surely, for all η of a countable dense set and hence for all η: u solves (NLS) in the sense of distributions. Finally $`\mathrm{Law}(u_L(t))=\mu_L\to\mu`$ by the invariance of μ<sub>L</sub> (`RESULT.md`, Lemma 0) and (Q4), so $`\mathrm{Law}(u(t))=\mu`$. This proves Theorem 1. □

*Remarks.* (i) The process u is stationary: $`\mathrm{Law}(u_L(\cdot+s))=\mathrm{Law}(u_L)`$ passes to the limit. (ii) The restriction to $`L\in2^{ℕ_0}`$ is not essential: Lemma 10 holds in the same way for periods L and $`L''\in[L,2L]`$. For other periods one has to assume (0.3) for them, and one needs Lemma 0 of `RESULT.md`, (Q1), (Q2) and (Q4) for them. (iii) If (0.3) holds with $`1-C\theta^{-c}`$ on its right side, then the sum over the blocks is $`\le CL^{-c'}`$, and (6.1) holds with $`L^{-c'}`$.

---

## 7. What this does and does not settle

**Proved here:** Theorem 1, that is, the implication "(N\*) with the probability (0.3) ⇒ the laws of the periodic Gibbs dynamics u<sub>L</sub> converge, for every odd power p ≥ 3". No growth bound for the linearised equation is assumed; (N\*) is implied by such a bound, but it is weaker.

**Not proved here:** the hypothesis (N\*). For every odd p ≥ 5 it is proved in `NOTE-NON-DEGENERACY-ODD-POWERS.md`, with another choice of N, and so the laws converge for these p (Theorem 3 there). For p > 6 neither of the two texts proves convergence in probability. For p ≤ 6 convergence in probability is proved by another method in `RESULT-LARGER-P.md`, without any hypothesis.

**What (N\*) says.** Suppose that (N\*) fails for a trajectory u and some Y, normalised by $`\sum_j\|PZ_Y(t_j^-)\|^2=1`$. Then there is a function Z on [0,T], a solution of the linearised equation up to jumps of size $`\le N\theta^{-\sigma}`$ of its modes ≤ N at the times t<sub>j</sub>, with $`Z(T^+)=0`$, $`\|P_{|D|\le K}Z(0)\|\le N\theta^{-\sigma}`$ and $`\max_j\|PZ(t_j^-)\|\ge J^{-1/2}`$. In short: *one and the same solution of the linearised equation is of size one at an intermediate time, and it is smaller by a fixed power of the cut-off at both ends.* (At the time 0 the failure of (N\*) controls only the modes ≤ K; the modes > K are small by Lemma 2 (b), (d), if u satisfies (T1).) The space of the possible Z has the dimension ≈ LJN, and the expected mechanism is that the coefficients $`V_\theta,U_\theta`$ contain the fluctuations of the waves with frequencies between N and θ, which are almost independent of the few modes of Z and prevent such an exact return. A proof has to turn this into a quantitative non-degeneracy statement which is uniform in Z (small ball estimates and a net argument). The difficulty is the uniform control of the terms of second and higher order in these waves, and of the places where |u| is small. For odd p ≥ 5 this is carried out in `NOTE-NON-DEGENERACY-ODD-POWERS.md`. For odd p ≥ 5 this is carried out in `NOTE-NON-DEGENERACY-ODD-POWERS.md`.

**Relation to convergence in probability.** The known proofs of convergence in probability need that the linearised flow does not amplify a source of size $`\theta^{-1/2}`$, and for p > 6 this is not known. Theorem 1 shows that for the *law* the amplification alone is harmless: what matters is only whether the amplified part can be compensated by a small change of unobserved data.

**What is due to others.** The invariant measures, the periodic flow and the first results in infinite volume: Bourgain; the bounds (Q1), (Q2) for the periodic solutions, which are uniform in L, and the convergence μ<sub>L</sub> → μ in (Q4) are quoted from Bringmann and Staffilani (arXiv:2505.22478v2); the inequalities (1.5): Brascamp and Lieb. The comparison of laws at a fixed observed path, by moving hidden data along the vector field (3.11), has the form of an integration by parts as in Bismut's formula and in proofs of the asymptotic strong Feller property; I have not found it used for dispersive equations with invariant measures, but no systematic search of the literature was made for this point.
