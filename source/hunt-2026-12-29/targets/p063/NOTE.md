*Written on 29 and 30 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited this text in a hostile way, found no gap and asked for six small corrections (`AUDIT.md`); five of them are carried out here, the sixth is an optional shortening of the proof of Lemma 2.10. Theorem A has a second proof by an AI agent that was given only the statement (`INDEPENDENT-PROOF-OTHER-SLOPES.md`). Theorem B was not reconstructed independently. The text is not refereed, and no human has checked it. The slopes 0 and 1, which this text leaves open, are treated in `NOTE-SLOPE-0.md` and `NOTE-SLOPE-1.md`; the conjecture in Section 4, item 6, is proved there and in `AUDIT-SLOPE-1.md`, Section 4. Added on 30 December 2026: a necessary and sufficient condition for (K) at the slope 1 is in `NOTE-SLOPE-1-CRITERION.md`. sha256 of the audited version: 41d9ca88cdec27ed8192a80c57dbc612a39d118a480a4ba0dfe6b7664145d940.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P063: constant slopes in Bourgain's compactness question for bilinear averages along smooth curves

## 1. Results

### 1.1 Setting

$`\alpha:ℝ\toℝ`$ is C<sup>∞</sup>, $`\tau\in C_c^\infty(ℝ)`$, τ ≢ 0, $`e(t)=e^{2\pi it}`$, ‖·‖ is the norm of $`L^2(ℝ)`$. For bounded measurable ω with compact support put
```math
T_\omega(f,g)(x)=\int f(x+\alpha(y))\,g(x+y)\,\omega(y)\,dy,\qquad\|T_\omega(f,g)\|\le\|\omega\|\,\|f\|\,\|g\| .\qquad(1.1)
```
(Cauchy–Schwarz with the factors $`\omega(y)f(x+\alpha(y))`$ and $`g(x+y)`$, then integrate in x.) We say that ω has property

* (K) if $`\{T_\omega(f,g)|_{[0,1]}:\|f\|,\|g\|\le1\}`$ is relatively compact in $`L^2[0,1]`$;
* (D<sub>r</sub>), $`r=1,2`$, if for every compact interval Q: $`\sup\{\|T_\omega(f,g)\|_{L^r(Q)}:\|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\to0`$ as N → ∞.

For ω = τ, (K) is Bourgain's property. Let $`U=\{\tau\ne0\}`$, $`E_a=\{y\in U:\alpha'(y)=a\}`$, $`𝒜=\{a:|E_a|>0\}`$ (a countable set). Consider
```math
|\{y\in U:e^{c\alpha(y)}=Ae^{cy}+B\}|=0\quad\text{for all real }c,A,B\text{ with }cAB\ne0,\qquad(1.3)
```
```math
(*)_a\qquad\lim_{|m|\to\infty}\ \sup_{\lambda\inℝ}\Bigl|\int_{E_a}\tau(y)e\bigl(\lambda(\alpha(y)-y)+my\bigr)dy\Bigr|=0,
```
```math
(**)_a\qquad\lim_{|\lambda|\to\infty}\ \sup_{\mu\inℝ}\Bigl|\int_{E_a}\tau(y)e\bigl(\lambda\alpha(y)+\mu y\bigr)dy\Bigr|=0 .
```

**Facts used from the literature.** Z. Wang, *Compactness of bilinear averages along smooth curves*, Hexagon 2612.09441v1 (27 Dec 2026; unrefereed), proves:

* (W0) (Section 2.1) Each of (K), (D<sub>1</sub>), (D<sub>2</sub>) passes from ω to ωb, b bounded measurable; and if $`ℝ=\bigcup P_k`$ is a countable measurable partition and all $`\omega1_{P_k}`$ have the property, so has ω. *(Proof: $`T_{\omega e(n\cdot)}(f,g)=e(-n\,\cdot)T_\omega(f,e(n\,\cdot)g)`$; approximate b in $`L^2(|\omega|^2dy)`$ by trigonometric sums and use (1.1).)*
* (W1) (Section 3.3, proof of Theorem 1.1) If (1.3) holds, every bounded measurable weight supported in $`U\setminus\bigcup_{a\in𝒜}E_a`$ has (K), (D<sub>1</sub>), (D<sub>2</sub>).
* (W2) (Theorem 1.2) Each of (K), (D<sub>1</sub>), (D<sub>2</sub>) for τ implies (1.3).
* (W3) (Proposition 2.1) (D<sub>1</sub>) ⇔ (D<sub>2</sub>) ⇒ (K).

(W1)–(W3) are used only for Corollaries 1.3, 1.4. Theorems A and B are proved here from scratch; for the word (K) in Theorem A see the remark after it.

### 1.2 Theorems

**Theorem A.** Let $`a\in𝒜\setminus\{0,1\}`$ and let (\*)<sub>a</sub> hold. Then
```math
\sup\{\|T_{\tau1_{E_a}}(f,g)\|_{L^2(ℝ)}:\ \|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\to0\qquad(N\to\infty),
```
and the same with $`\hat g=0`$ on $`(-N,N)`$ instead of $`\hat f=0`$. In particular $`\tau1_{E_a}`$ has (D<sub>1</sub>), (D<sub>2</sub>) and (K).

*Remark: (K) for* $`\omega=\tau1_{E_a}`$ (this text is from the audit). Let Q′ be a compact interval containing $`[0,1]+\alpha(\mathrm{supp}\,\tau)`$ and let κ > 0. Choose N with $`\|T_\omega(f,g)\|\le\kappa`$ for all $`\|f\|,\|g\|\le1`$ with $`\hat f=0`$ on $`(-N,N)`$. On $`\{f:\hat f=0\text{ off }[-N,N]\}`$ the map $`f\mapsto1_{Q'}f`$ is Hilbert–Schmidt, so there are $`f_1,\dots,f_r\in L^2`$ such that every such f with $`\|f\|\le1`$ satisfies $`\|1_{Q'}(f-f_j)\|\le\kappa`$ for some j. On [0,1] the function $`T_\omega(f,g)`$ depends only on $`1_{Q'}f`$, so by (1.1) it is within κ‖ω‖ of $`T_\omega(f_j,g)`$. Finally $`g\mapsto T_\omega(f_j,g)|_{[0,1]}`$ has the kernel $`\omega(z-x)f_j(x+\alpha(z-x))`$, whose $`L^2(dx\,dz)`$ norm is at most $`\|\omega\|\|f_j\|`$, so it is compact. Hence the set in (K) is totally bounded.

**Theorem B.** There are $`\alpha\in C^\infty(ℝ)`$ and a compact $`E\subset[0,1]`$, $`|E|\ge\frac12`$, such that for every $`\tau\in C_c^\infty((0,1))`$ with $`|E\cap\{\tau\ne0\}|>0`$: 𝒜 = {1} and $`E_1=E\cap U`$ up to a null set; (1.3)
holds; (\*)<sub>1</sub> holds; but (K), (D<sub>1</sub>) and (D<sub>2</sub>) fail.

**Lemma 1.1.** (i) $`(**)_a\Rightarrow(*)_a`$ for every a. (ii) If a ≠ 1, then $`(*)_a\Leftrightarrow(**)_a`$. (iii) $`(**)_1`$ holds if and only if (\*)<sub>1</sub> holds and $`\int_{E_1}|\tau(y)|e(\lambda(\alpha(y)-y))\,dy\to0`$ as $`|\lambda|\to\infty`$.

**Lemma 1.2 (necessity).** (K) for τ implies (\*)<sub>a</sub> for every a ∈ 𝒜. (D<sub>1</sub>) for τ implies $`(**)_a`$ for every a ∈ 𝒜.

**Corollary 1.3 (complete answer without the slopes 0 and 1).** If $`|E_0|=|E_1|=0`$, then
```math
\text{(K)}\iff(\mathrm D_1)\iff(\mathrm D_2)\iff\text{(1.3) and }(*)_a\text{ for every }a\in𝒜 .
```

*Proof.* (D<sub>1</sub>) ⇔ (D<sub>2</sub>) ⇒ (K) is (W3); (K) implies (1.3) by (W2) and (\*)<sub>a</sub> by Lemma 1.2. Conversely let (1.3) and all (\*)<sub>a</sub> hold. By (W1) the weight $`\tau1_{U\setminus\bigcup_{𝒜}E_a}`$ has (D<sub>2</sub>), by Theorem A each
$`\tau1_{E_a}`$, a ∈ 𝒜, has (D<sub>2</sub>), and by (W0) τ has (D<sub>2</sub>). □

**Corollary 1.4 (all smooth maps: only the slopes 0 and 1 remain).** Let P be one of (K), (D<sub>1</sub>), (D<sub>2</sub>). Then τ has P if and only if (1.3) holds, (\*)<sub>a</sub> holds for every $`a\in𝒜\setminus\{0,1\}`$, and $`\tau1_{E_0}`$, $`\tau1_{E_1}`$ have P.
*Proof.* As before, with (W0) for the necessity of the last condition. □

So the question "do (1.3) and (\*)<sub>a</sub>, a ∈ 𝒜, imply (K)?" has the answer **yes if $`𝒜\cap\{0,1\}=\emptyset`$** and **no in general**, because of the slope 1.

### 1.3 Proofs of Lemmas 1.1 and 1.2

*Lemma 1.1.* Let $`\varphi_a(y)=\alpha(y)-ay`$, $`w=\tau1_{E_a}`$ and $`b(\lambda,n)=\int w(y)e(\lambda\varphi_a(y)+ny)\,dy`$. Then
```math
(*)_a\iff\sup\{|b(\lambda,n)|:|n-(a-1)\lambda|\ge M\}\to0\ (M\to\infty),\qquad(**)_a\iff\sup_n|b(\lambda,n)|\to0\ (|\lambda|\to\infty).
```
(i) Let κ > 0 and choose L with $`\sup_n|b(\lambda,n)|\le\kappa`$ for $`|\lambda|\ge L`$. The set $`\{we(\lambda\varphi_a):|\lambda|\le L\}`$ is compact in L<sup>1</sup>, so by the Riemann–Lebesgue lemma $`|b(\lambda,n)|\le\kappa`$ for $`|\lambda|\le L`$, $`|n|\ge M_0`$. If $`|n-(a-1)\lambda|\ge M:=M_0+|a-1|L`$, then
$`|\lambda|\ge L`$ or $`|n|\ge M_0`$.

(ii) Let a ≠ 1, let (\*)<sub>a</sub> hold and suppose $`|b(\lambda_j,n_j)|\ge\kappa>0`$ with $`|\lambda_j|\to\infty`$. By (\*)<sub>a</sub> the numbers $`n_j-(a-1)\lambda_j`$ are bounded, so $`|n_j|\ge c|\lambda_j|`$ for large j, with c > 0. Let $`h_j=1/(2n_j)`$. Since $`e(n_j(y+h_j))=-e(n_jy)`$,
```math
2|b(\lambda_j,n_j)|\le\int\bigl|(we(\lambda_j\varphi_a))(y)-(we(\lambda_j\varphi_a))(y+h_j)\bigr|dy\le\|w-w(\cdot+h_j)\|_1+C|\lambda_j|\sup_{y\in E_a}|\varphi_a(y+h_j)-\varphi_a(y)| .
```
As $`\varphi_a'=0`$ on E<sub>a</sub>, the last supremum is $`O(h_j^2)`$, and the right side is $`o(1)+O(|\lambda_j|/n_j^2)=o(1)`$, a contradiction.

(iii) For a = 1, (\*)<sub>1</sub> says that $`b(\lambda,n)\to0`$ as $`|n|\to\infty`$ uniformly in λ. Given this, $`(**)_1`$ says that $`b(\lambda,n)\to0`$ as $`|\lambda|\to\infty`$ uniformly on bounded sets of n; as b is Lipschitz in n, this means: for each fixed n. If the image of $`|\tau|1_{E_1}dy`$ under φ<sub>1</sub> is
Rajchman (Fourier transform tending to 0 at infinity), then so is the image of $`\tau e(n\cdot)1_{E_1}dy`$, which has a bounded density with respect to it (approximate the density in L<sup>1</sup> by trigonometric sums). Conversely let $`(**)_1`$ hold. $`C_c^\infty(ℝ)`$ is dense in $`L^1(|\tau|1_{E_1}dy)`$, so for κ > 0 there is
$`\psi\in C_c^\infty`$ with $`\int_{E_1}||\tau|-\psi\tau|\le\kappa`$, and with $`\psi(y)=\int\hat\psi(k)e(ky)dk`$ we get $`|\int_{E_1}|\tau|e(\lambda\varphi_1)|\le\kappa+\|\hat\psi\|_1\sup_\mu|\int_{E_1}\tau e(\lambda\alpha+\mu y)|`$. □

*Lemma 1.2.* By (W0) the properties pass to $`w=\tau1_{E_a}`$. Let $`\chi\in C_c^\infty`$ be 1 on an interval that contains $`x+\alpha(y)`$, x+y for $`x\in[0,1]`$, $`y\in\mathrm{supp}\,\tau`$. For $`\lambda,\mu\inℝ`$ let $`f=e(\lambda\cdot)\chi`$, $`g=e(\mu\cdot)\chi`$. For $`x\in[0,1]`$
```math
T_w(f,g)(x)=e((\lambda+\mu)x)\int_{E_a}\tau(y)e(\lambda\alpha(y)+\mu y)\,dy .\qquad(1.4)
```
Suppose (\*)<sub>a</sub> fails: there are λ<sub>j</sub> and $`|m_j|\to\infty`$ for which the integral in (\*)<sub>a</sub> has modulus ≥ κ > 0. With $`\lambda=\lambda_j`$, $`\mu=m_j-\lambda_j`$ the function (1.4) is $`e(m_jx)`$ times a constant of modulus ≥ κ. These functions tend weakly to 0 in $`L^2[0,1]`$ and have norm
≥ κ, so (K) fails. Suppose $`(**)_a`$ fails: there are $`|\lambda_j|\to\infty`$, μ<sub>j</sub> for which the integral in (1.4) has modulus ≥ κ. The parts of $`\hat f=\hat\chi(\cdot-\lambda_j)`$ on $`(-|\lambda_j|/2,|\lambda_j|/2)`$ tend to 0 in L<sup>2</sup> and $`\|T_w(f,g)\|_{L^1[0,1]}\ge\kappa`$, so (D<sub>1</sub>) fails. □

## 2. Proof of Theorem A

Throughout this section $`a\inℝ\setminus\{0,1\}`$ is fixed, $`\alpha\in C^\infty(ℝ)`$ is real, $`e(t)=e^{2\pi it}`$,
$`\hat F(\xi)=\int F(u)e(-\xi u)\,du`$, ‖·‖ is the norm of $`L^2(ℝ)`$, $`\langle F,V\rangle=\int F\overline V`$, and for an interval
J the operator P<sub>J</sub> is the projection $`\widehat{P_JF}=1_J\hat F`$. "F ∈ J" means that $`\hat F=0`$ outside J.

### 2.1 Setting and first reductions

**The set E.** We consider bounded measurable sets E, $`|E|>0`$, with

* (E1) α′ = a on E, and every point of E is an accumulation point of E;
* (E2) E is contained in a compact interval I<sub>0</sub> on which $`|\alpha'-a|\le\frac12\min(|a|,|a-1|)`$;
* (E3) $`\varepsilon_0(\lambda):=\sup_{\mu\inℝ}\bigl|\int_E e(\lambda\alpha(y)+\mu y)\,dy\bigr|\to0`$ as $`|\lambda|\to\infty`$.

Put $`\varphi(y)=\alpha(y)-ay`$. By (E1), φ′ = 0 on E; if $`\varphi^{(j)}=0`$ on E then $`\varphi^{(j+1)}=0`$ on E, because
$`\varphi^{(j+1)}(y)`$ is a limit of difference quotients of $`\varphi^{(j)}`$ along points of E. So all derivatives of φ of order
≥ 1 vanish on E, and by Taylor's formula for every m ≥ 1 there is C<sub>m</sub> with
```math
|\varphi(y+t)-\varphi(y)|\le C_m|t|^m\qquad(y\in E,\ |t|\le1).\qquad(2.1)
```

**The form.** For $`\omega\in L^2(ℝ)`$ supported in E let
```math
\Lambda_\omega(F,G,H)=\iint\omega(y)F(x+\alpha(y))G(x+y)H(x)\,dx\,dy .
```
By Cauchy–Schwarz with the two factors $`\omega(y)F(x+\alpha(y))`$ and $`G(x+y)H(x)`$ the integral converges absolutely and
```math
|\Lambda_\omega(F,G,H)|\le\|\omega\|\,\|F\|\,\|G\|\,\|H\| .\qquad(2.2)
```

**Theorem A'.** Let $`a\ne0,1`$, let E satisfy (E1)–(E3) and let $`\omega\in L^2`$ be supported in E. Then
```math
\sup\{|\Lambda_\omega(F,G,H)|:\ \|F\|,\|G\|,\|H\|\le1,\ \hat F=0\text{ on }(-N,N)\}\longrightarrow0\qquad(N\to\infty),
```
and the same holds with $`\hat F=0`$ replaced by $`\hat G=0`$.

**Theorem A' implies Theorem A.** Let τ, E<sub>a</sub> be as in Theorem A and let E′ be the set of those points of E<sub>a</sub> that are
density points of E<sub>a</sub>. Then $`|E_a\setminus E'|=0`$, so each point of E′ is a density point of E′. As E′ lies in the compact set
$`\mathrm{supp}\,\tau\cap\{\alpha'=a\}`$, finitely many disjoint intervals $`I^{(1)},\dots,I^{(k)}`$ as in (E2) cover E′. Let $`E^{(j)}`$ be
$`E'\cap I^{(j)}`$ without the end points of $`I^{(j)}`$ (empty sets $`E^{(j)}`$ are dropped); then (E1), (E2) hold for $`E^{(j)}`$. We check (E3). Let $`b\in L^1(E')`$ and κ > 0.
Since τ ≠ 0 on E′, $`C_c^\infty(ℝ)`$ is dense in $`L^1(|\tau|1_{E'}dy)`$, so there is $`\psi\in C_c^\infty`$ with
$`\int_{E'}|b-\psi\tau|\le\kappa`$. As $`\psi(y)=\int\hat\psi(k)e(ky)\,dk`$ with $`\hat\psi\in L^1`$,
```math
\sup_\mu\Bigl|\int_{E'}b(y)e(\lambda\alpha(y)+\mu y)\,dy\Bigr|\le\kappa+\|\hat\psi\|_1\sup_\mu\Bigl|\int_{E_a}\tau(y)e(\lambda\alpha(y)+\mu y)\,dy\Bigr| .\qquad(2.3)
```
By Lemma 1.1, hypothesis (\*)<sub>a</sub> is the statement that the last supremum tends to 0 as $`|\lambda|\to\infty`$. So (E3) holds for each
$`E^{(j)}`$ (take $`b=1_{E^{(j)}}`$). Theorem A' applied to $`\omega=\tau1_{E^{(j)}}`$ and summed over j gives Theorem A. □

**Bounded weights.** By (2.2) and density it is enough to prove Theorem A' for bounded ω, and by homogeneity we may assume
```math
|\omega|\le1_E,\qquad \|\omega\|\le1 .\qquad(2.4)
```
From now on ω is fixed with (2.4) and $`\Lambda=\Lambda_\omega`$.

### 2.2 Three elementary facts

**Lemma 2.1.** There is C<sub>a</sub> such that for all measurable $`|\omega'|\le1_E`$ and all $`F,G,H`$, with $`\{X,Y,Z\}=\{F,G,H\}`$ in any order,
```math
\iint|\omega'(y)F(x+\alpha(y))G(x+y)H(x)|\,dx\,dy\le C_a\|X\|_1\|Y\|\,\|Z\| .
```

*Proof.* By Cauchy–Schwarz the left side is at most $`(\iint_{ℝ\times E}|X||Y|^2)^{1/2}(\iint_{ℝ\times E}|X||Z|^2)^{1/2}`$ with the
arguments as in the integral. Take the argument of the squared function as a new variable in place of x. Then, for fixed value of that
variable, the argument of X is, up to an additive constant and as a function of $`y\in E\subset I_0`$, one of the functions
$`\pm y,\ \pm\alpha(y),\ \pm(y-\alpha(y))`$. By (E2) these are injective on I<sub>0</sub> with derivative of modulus $`\ge\frac12\min(1,|a|,|a-1|)`$. So the
y-integral of |X| is $`\le C_a\|X\|_1`$ with $`C_a=2/\min(1,|a|,|a-1|)`$. □

**Fourier side.** Let
```math
B(\xi,n)=\int\omega(y)e(\xi\varphi(y)+ny)\,dy .
```
By Plancherel $`\int|B(\xi,n)|^2dn=\|\omega\|^2\le1`$ for every ξ. For Schwartz functions $`F,G,H`$ Fourier inversion and Fubini give
```math
\Lambda(F,G,H)=\iint\hat F(\xi)\hat G(\eta)\hat H(-\xi-\eta)B(\xi,a\xi+\eta)\,d\xi\,d\eta .\qquad(2.5)
```
For any measurable $`S\subsetℝ^2`$, Cauchy–Schwarz (factors $`\hat F(\xi)B(\xi,a\xi+\eta)`$ and $`\hat G(\eta)\hat H(-\xi-\eta)`$) gives
```math
\iint_S|\hat F(\xi)\hat G(\eta)\hat H(-\xi-\eta)B(\xi,a\xi+\eta)|\,d\xi\,d\eta\le \sup_{\xi}\Bigl(\int_{\{n:(\xi,n-a\xi)\in S\}}|B(\xi,n)|^2dn\Bigr)^{1/2}\|F\|\,\|G\|\,\|H\| ,\qquad(2.6)
```
where the supremum is over the ξ in the support of F̂. In particular both sides of (2.5) are continuous on $`L^2\times L^2\times L^2`$, and
(2.5) holds for all $`F,G,H\in L^2`$.

**Pairs of windows.** A *pair* is $`\pi=(I,J)`$ with bounded intervals I, J; $`|\pi|=\max(|I|,|J|)`$; π′ ⊂ π means I′ ⊂ I, J′ ⊂ J.
Let $`N_\pi=aI+J`$, an interval of length $`|a||I|+|J|`$, let 2N<sub>π</sub> be the interval with the same centre and twice the length, and
```math
w(\pi)=\sup_{\xi\in I}\Bigl(\int_{2N_\pi}|B(\xi,n)|^2dn\Bigr)^{1/2},\qquad \|\Lambda\|_\pi=\sup\{|\Lambda(F,G,H)|:\|F\|,\|G\|,\|H\|\le1,\ F\in I,\ G\in J\}.
```
If ξ ∈ I, η ∈ J then $`a\xi+\eta\in N_\pi`$. If π′ ⊂ π then $`N_{\pi'}\subset N_\pi`$ and hence $`2N_{\pi'}\subset2N_\pi`$. So by (2.6)
```math
\|\Lambda\|_\pi\le w(\pi)\le1,\qquad \|\Lambda\|_{\pi'}\le\|\Lambda\|_\pi,\quad w(\pi')\le w(\pi)\quad(\pi'\subset\pi).\qquad(2.7)
```
Put $`\lambda(\pi)=\|\Lambda\|_\pi/w(\pi)\in[0,1]`$ (and $`\lambda(\pi)=0`$ if $`w(\pi)=0`$).

**Lemma 2.2 (commutator).** For every m ≥ 1 there is C′<sub>m</sub> (depending on $`m,E,\alpha`$) such that for R ≥ 1, S ≥ 1, ξ ∈ ℝ, $`|\kappa|\le R`$ and every
interval 𝒩 ⊂ ℝ (bounded or not)
```math
\Bigl(\int_{𝒩}|B(\xi+\kappa,n)|^2dn\Bigr)^{1/2}\le\Bigl(\int_{𝒩+[-S,S]}|B(\xi,n)|^2dn\Bigr)^{1/2}+C'_mRS^{-m}.
```

*Proof.* By monotone convergence let 𝒩 be bounded. For $`g\in L^2`$ write $`\check g(n)=\int g(y)e(ny)dy`$. Choose a smooth ψ with
$`0\le\psi\le1`$, ψ = 1 on 𝒩, ψ = 0 off $`𝒩+[-S,S]`$, such that ψ′ is supported in two intervals of length S and
$`|\psi^{(j)}|\le c_jS^{-j}`$, where c<sub>j</sub> depends only on j. Let T<sub>ψ</sub> be the operator $`(T_\psi g)^\vee=\psi\check g`$; it is convolution with a function k, and
integration by parts gives
```math
|k(t)|\le c'_jS^{1-j}|t|^{-j}\qquad(j\ge1).\qquad(2.8)
```
Let $`g(y)=\omega(y)e(\xi\varphi(y))`$, so $`B(\xi,\cdot)=\check g`$ and $`B(\xi+\kappa,\cdot)=(e(\kappa\varphi)g)^\vee`$. Then
```math
\|1_{𝒩}B(\xi+\kappa,\cdot)\|\le\|T_\psi(e(\kappa\varphi)g)\|\le\|e(\kappa\varphi)T_\psi g\|+\|T_\psi(e(\kappa\varphi)g)-e(\kappa\varphi)T_\psi g\| .
```
The first term on the right is $`\|\psi\check g\|\le\|1_{𝒩+[-S,S]}B(\xi,\cdot)\|`$. The function in the second term is
$`y\mapsto\int k(y-y')\bigl(e(\kappa\varphi(y'))-e(\kappa\varphi(y))\bigr)g(y')\,dy'`$, where only y′ ∈ E matter. By (2.1) the bracket is at most
$`2\pi RC_m|y-y'|^m`$ if $`|y-y'|\le1`$, and at most 2 always. So the second term is $`\le\|K\|_1\|g\|`$ with $`K(t)=|k(t)|\min(2\pi RC_m|t|^m,2)`$ for $`|t|\le1`$ and
$`K(t)=2|k(t)|`$ for $`|t|>1`$. Use (2.8) with j = 1 for $`|t|\le1/S`$, with $`j=m+2`$ for $`1/S<|t|\le1`$ and with $`j=m+1`$ for $`|t|>1`$:
```math
\|K\|_1\lesssim_mR\int_{|t|\le1/S}|t|^{m-1}dt+RS^{-m-1}\int_{|t|>1/S}|t|^{-2}dt+S^{-m}\int_{|t|>1}|t|^{-m-1}dt\lesssim_mRS^{-m}.\ \square
```

### 2.3 Bounded functions without heavy windows

In this subsection only a ≠ 1, boundedness of E, (E1) and (E3) are used (a = 0 is allowed). Put $`\varepsilon(L)=\sup_{|\lambda|\ge L}\varepsilon_0(\lambda)`$, so
$`\varepsilon(L)\to0`$ by (E3).

**Proposition 2.3.** For all κ > 0, M ≥ 1 there is $`\eta=\eta(\kappa,M)>0`$, and for every $`\epsilon\in(0,1)`$ there is $`R_*=R_*(\kappa,M,\epsilon)`$, such that
the following holds for $`R\ge R_*`$. Let ω′ be measurable with $`|\omega'|\le1_E`$, let $`\|F\|,\|G\|,\|H\|\le M`$, $`|F|\le M`$, $`|G|\le M`$, let F be C<sup>1</sup> with
$`|F'|\le MR`$, and suppose $`\|P_JF\|\le\eta`$ for all intervals J of length R<sup>ϵ</sup>. Then $`|\Lambda_{\omega'}(F,G,H)|\le\kappa`$.
($`\eta,R_*`$ depend also on E, α, but not on $`\omega',F,G,H`$, and η does not depend on ϵ.)

*Proof.* C denotes constants depending on $`E,\alpha,M`$ only, and o(1) a quantity bounded by a function of R that depends on $`E,\alpha,M,\epsilon`$ only and
tends to 0 as R → ∞. Let $`C_1\ge1`$ with $`E\cup\alpha(E)\subset[-C_1,C_1]`$.

*Step 0: localization.* For j ∈ ℤ let $`I_j=[j,j+1)`$, $`I_j^*=[j-C_1,j+1+C_1]`$. If $`x\in I_j`$, y ∈ E then $`x+\alpha(y),x+y\in I_j^*`$. With
$`f_j=\|F1_{I_j^*}\|`$, $`g_j=\|G1_{I_j^*}\|`$, $`h_j=\|H1_{I_j}\|`$, (2.2) gives $`|\Lambda_{\omega'}(F,G,H1_{I_j})|\le Cf_jg_jh_j`$, and
$`\sum f_j^2,\sum g_j^2,\sum h_j^2\le C`$. The j with $`f_j\le\kappa_1`$ contribute together at most Cκ<sub>1</sub>; choose κ<sub>1</sub> so that this is ≤ κ/2. There are at most
$`C\kappa_1^{-2}`$ other j. So it suffices to show: for each $`\kappa_2>0`$, if η is small in terms of κ<sub>2</sub> and R is large, then
$`|\Lambda_{\omega'}(F,G,H1_{I_j})|\le\kappa_2`$ for every j. By translation let j = 0. Let $`\chi\in C_c^\infty(ℝ)`$ be a fixed function with $`0\le\chi\le1`$ and χ = 1 on
$`I_0^*`$. Replacing F by Fχ and G by $`G1_{I_0^*}`$ does not change $`\Lambda_{\omega'}(F,G,H1_{I_0})`$. Moreover $`|(F\chi)'|\le CR`$, and
$`\|P_J(F\chi)\|\le\int|\hat\chi(s)|\,\|P_{J-s}F\|\,ds\le C\eta`$ for $`|J|=R^\epsilon`$. So from now on
```math
\mathrm{supp}\,F,\mathrm{supp}\,G\subset[-C,C],\quad|F|,|G|\le M,\quad|F'|\le CR,\quad\|P_JF\|\le C\eta\ (|J|=R^\epsilon),\quad\|H\|\le M,
```
and we have to show that $`\Lambda:=\Lambda_{\omega'}(F,G,H)`$ satisfies $`|\Lambda|\le\kappa_2`$.

*Step 1: removing H, ω′ and G.* Notation: $`D_sF(u)=F(u)\overline{F(u+s)}`$, $`E_t=E\cap(E-t)`$, $`s(y,t)=\alpha(y+t)-\alpha(y)`$. By Cauchy–Schwarz in x, writing the
square as a double integral over y, $`y'=y+t`$ and substituting $`u=x+\alpha(y)`$,
```math
|\Lambda|^2\le C\int_{|t|\le2C_1}\int_{E_t}\omega'(y)\overline{\omega'(y+t)}\,\Phi_t(y)\,dy\,dt,\qquad \Phi_t(y)=\int D_{s(y,t)}F(u)\,D_tG(u+y-\alpha(y))\,du .
```
By Cauchy–Schwarz in (t,y), $`|\Lambda|^4\le C\int_{|t|\le2C_1}\int_{E_t}|\Phi_t(y)|^2dy\,dt`$. In
$`|\Phi_t(y)|^2=\iint D_sF(u)\overline{D_sF(u')}D_tG(u+y-\alpha(y))\overline{D_tG(u'+y-\alpha(y))}\,du\,du'`$ put $`u'=u+r`$ and $`v=u+y-\alpha(y)`$:
```math
|\Phi_t(y)|^2=\iint K_{r,s(y,t)}(v-y+\alpha(y))\,\Gamma_{r,t}(v)\,dr\,dv,\quad K_{r,s}(u)=D_sF(u)\overline{D_sF(u+r)},\quad\Gamma_{r,t}(v)=D_tG(v)\overline{D_tG(v+r)} .
```
Here $`|\Gamma_{r,t}|\le M^4`$, and $`\Gamma_{r,t}(v)=0`$ unless (r,v) lies in a fixed bounded set ℛ. Since $`-y+\alpha(y)=-(1-a)y+\varphi(y)`$, Cauchy–Schwarz in
$`(t,r,v)`$ gives
```math
|\Lambda|^8\le C\int_{|t|\le2C_1}X(t)\,dt,\qquad X(t)=\iint_{ℛ}\Bigl|\int_{E_t}K_{r,s(y,t)}\bigl(v-(1-a)y+\varphi(y)\bigr)dy\Bigr|^2dr\,dv .\qquad(2.9)
```

*Step 2: freezing on cells.* Let $`l=R^{-\epsilon}`$, fix an integer $`m\ge2/\epsilon`$, so $`Rl^m\le R^{-1}`$, and fix t. Divide $`[-C_1,C_1]`$ into cells Y of length l (shrink l by a
bounded factor to make this exact; this changes nothing below). For $`y,y'\in Y\cap E_t`$ we have $`y,y',y+t,y'+t\in E`$, and (2.1) gives
$`|\varphi(y)-\varphi(y')|\le Cl^m`$ and, as $`s(y,t)=at+\varphi(y+t)-\varphi(y)`$, $`|s(y,t)-s(y',t)|\le Cl^m`$. (Constants depend here on m, hence on ϵ; this only
affects o(1) terms.) For $`Y\cap E_t\ne\emptyset`$ choose $`y_Y\in Y\cap E_t`$, $`\varphi_Y=\varphi(y_Y)`$, $`s_Y=s(y_Y,t)`$. Since $`K_{r,s}(u)`$ is Lipschitz in (u,s) with constant CR,
replacing $`\varphi(y),s(y,t)`$ by $`\varphi_Y,s_Y`$ in the inner integral of (2.9) costs $`O(Rl^m)=o(1)`$. Next replace $`1_{E_t}`$ on Y by its mean
$`\theta_Y=|E_t\cap Y|/l`$. This costs at most $`C\|1_{E_t}-𝔼_l1_{E_t}\|_{L^1}`$, where 𝔼<sub>l</sub> is averaging over cells. As $`\{1_{E_t}:|t|\le2C_1\}`$ is compact in L<sup>1</sup>
and the 𝔼<sub>l</sub> are contractions on L<sup>1</sup> tending strongly to the identity, this is o(1) uniformly in t. So on ℛ the inner integral is $`k_0(r,v)+o(1)`$ with
```math
k_0(r,v)=\sum_Yl\theta_Y\,(𝒜K_{r,s_Y})(v+c_Y),\qquad𝒜K(u)=\frac1l\int_{-l/2}^{l/2}K(u-(1-a)y)\,dy ,
```
with real numbers c<sub>Y</sub>. 𝒜 is the Fourier multiplier with symbol $`𝔪(\zeta)=\frac{\sin(\pi(1-a)l\zeta)}{\pi(1-a)l\zeta}`$, and
$`|𝔪(\zeta)|^2\le C(1+l|\zeta|)^{-2}`$ because a ≠ 1. Let $`f_s=D_sF`$. Then
```math
\hat K_{r,s}(\zeta)=\int\hat f_s(k)\,\overline{\hat f_s(k-\zeta)}\,e(-(k-\zeta)r)\,dk .
```
By Plancherel in v, then in r (over ℝ), and Cauchy–Schwarz in Y,
```math
\iint|k_0|^2dv\,dr=\int|𝔪(\zeta)|^2\int\Bigl|\sum_Yl\theta_Ye(c_Y\zeta)\hat f_{s_Y}(k)\overline{\hat f_{s_Y}(k-\zeta)}\Bigr|^2dk\,d\zeta \le\iint|𝔪(\zeta)|^2\,\Xi(k)\,\Xi(k-\zeta)\,dk\,d\zeta,
```
where $`\Xi(k)=\sum_Yl\theta_Y|\hat f_{s_Y}(k)|^2`$. Here $`\int\Xi=\sum_Yl\theta_Y\|f_{s_Y}\|^2\le C`$, and $`\int(1+l|\zeta|)^{-2}\Xi(k-\zeta)d\zeta\le C\sup_{|J|=1/l}\int_J\Xi`$. Finally
$`\int_J\Xi=\sum_Y\int_{Y\cap E_t}\|P_Jf_{s_Y}\|^2dy`$ and $`\|f_s-f_{s'}\|\le CR|s-s'|`$. Altogether
```math
X(t)\le o(1)+C\sup_{|J|=1/l}\int_{E_t}\|P_JD_{s(y,t)}F\|^2dy .\qquad(2.10)
```

*Step 3: averaging over y.* The integral in (2.10) is continuous in the centre of J, so there is a measurable choice J(t), $`|J(t)|=1/l`$, for which it is at least half
of the supremum. Let k<sub>J</sub> be the centre of $`J=J(t)`$. The function $`\Psi(k)=4\bigl(\frac{\sin\pi lk}{\pi lk}\bigr)^2`$ is ≥ 1 for $`|k|\le1/(2l)`$ and is the Fourier transform of
$`k_l(\sigma)=4l^{-1}(1-|\sigma|/l)_+`$. So, with $`f=D_sF`$ and $`\int f(u)\overline{f(u+\sigma)}du=\int|\hat f(k)|^2e(-k\sigma)dk`$,
```math
\|P_JD_sF\|^2\le\int\Psi(k-k_J)|\hat f(k)|^2dk=\int k_l(\sigma)e(k_J\sigma)\int D_sF(u)\overline{D_sF(u+\sigma)}\,du\,d\sigma .
```
Now $`D_sF(u)\overline{D_sF(u+\sigma)}=D_\sigma F(u)\overline{D_\sigma F(u+s)}`$, whose u-integral is $`\int|\widehat{D_\sigma F}(\zeta)|^2e(-\zeta s)\,d\zeta`$. Insert $`s=s(y,t)`$, integrate over
$`y\in E_t`$ first and take absolute values afterwards:
```math
|\Lambda|^8\le o(1)+\frac Cl\int_{|\sigma|\le l}\int|\widehat{D_\sigma F}(\zeta)|^2𝒩(\zeta)\,d\zeta\,d\sigma,\qquad 𝒩(\zeta)=\int_{|t|\le2C_1}\Bigl|\int_{E_t}e(-\zeta s(y,t))\,dy\Bigr|dt .\qquad(2.11)
```
With $`q(y)=1_E(y)e(\zeta\alpha(y))`$ the inner integral is $`\int q(y)\overline{q(y+t)}dy=\int|\hat q(k)|^2e(-kt)dk`$, so
```math
𝒩(\zeta)\le C\Bigl(\int|\hat q|^4\Bigr)^{1/2}\le C\sup_k|\hat q(k)|\,\|q\|\le C\varepsilon_0(\zeta).
```

*Step 4: conclusion.* Let L ≥ 1. As $`\int|\widehat{D_\sigma F}|^2=\|D_\sigma F\|^2\le C`$, the part $`|\zeta|\ge L`$ of (2.11) is $`\le C\varepsilon(L)`$. For $`|\zeta|\le L`$ use 𝒩 ≤ C and
$`\widehat{D_\sigma F}(\zeta)=\int g_\zeta(k)e(-(k-\zeta)\sigma)dk`$, $`g_\zeta(k)=\hat F(k)\overline{\hat F(k-\zeta)}`$. The function
$`\psi_2(\sigma)=4\bigl(\frac{\sin(\pi\sigma/2)}{\pi\sigma/2}\bigr)^2`$ is ≥ 0, is ≥ 1 on $`[-1,1]`$, and $`\hat\psi_2`$ is bounded and supported in $`[-1,1]`$. Hence
```math
\frac1l\int_{|\sigma|\le l}|\widehat{D_\sigma F}(\zeta)|^2d\sigma\le\frac1l\int\psi_2(\sigma/l)\Bigl|\int g_\zeta(k)e(-k\sigma)dk\Bigr|^2d\sigma \le C\iint_{|k-k'|\le1/l}|g_\zeta(k)g_\zeta(k')|\,dk\,dk'\le C\|g_\zeta\|_1\sup_{|J|=2/l}\int_J|g_\zeta| .
```
Here $`\|g_\zeta\|_1\le C`$ and $`\int_J|g_\zeta|\le\|P_JF\|\,\|P_{J-\zeta}F\|\le C\eta^2`$, since J is covered by a bounded number of intervals of length R<sup>ϵ</sup>. So
```math
|\Lambda|^8\le o(1)+C\varepsilon(L)+CL\eta^2 .
```
Choose L with $`C\varepsilon(L)\le\kappa_2^8/3`$, then η with $`CL\eta^2\le\kappa_2^8/3`$, then R<sub>\*</sub>. □

### 2.4 Light sequences do not contribute

**Ultrapowers.** Let $`R_i\ge2`$ be a sequence with $`R_i\to\infty`$, and fix a non-principal ultrafilter 𝒰 on ℕ. "For almost all i" means for all i in some set
of 𝒰; lim<sub>𝒰</sub> is the limit along 𝒰 (it exists for bounded sequences). Let ℋ be the space of bounded sequences (F<sub>i</sub>) in $`L^2(ℝ)`$ modulo
the sequences with $`\lim_{𝒰}\|F_i\|=0`$. It is a Hilbert space (complete, as every ultrapower of a Banach space) with inner product
$`\langle[F_i],[V_i]\rangle=\lim_{𝒰}\langle F_i,V_i\rangle`$. A uniformly bounded sequence of operators on L<sup>2</sup> acts on ℋ. By (2.2) every sequence of forms $`\Lambda_{\omega_i}`$ with
$`\sup_i\|\omega_i\|<\infty`$ defines a bounded form $`\Lambda([F_i],[G_i],[H_i])=\lim_{𝒰}\Lambda_{\omega_i}(F_i,G_i,H_i)`$ on ℋ<sup>3</sup>.

Let <sup>\*</sup> ℝ be the ordered field of all real sequences modulo equality for almost all i, and let
```math
𝔬=\{[x_i]\in{}^*ℝ:\ \text{for every real }\epsilon>0,\ |x_i|\le R_i^\epsilon\text{ for almost all }i\}.
```
𝔬 is a convex subgroup of <sup>\*</sup> ℝ and is stable under multiplication by real numbers. So $`\Gamma={}^*ℝ/𝔬`$ is a totally ordered real vector space
(multiplication by negative numbers reverses the order). For p ∈ Γ, a representative (x<sub>i</sub>) of p, and ϵ > 0 let
```math
P^\epsilon_p=[P_{[x_i-R_i^\epsilon,\,x_i+R_i^\epsilon]}]\quad\text{on }ℋ,\qquad \mu_F(p)=\lim_{\epsilon\to0}\|P^\epsilon_pF\|^2=\inf_{\epsilon>0}\|P_p^\epsilon F\|^2 .
```
The operator $`P_p^\epsilon`$ depends on the representative, but for two representatives the windows with exponent ϵ/2 of one are, for almost all i, contained in the windows with
exponent ϵ of the other; so $`\mu_F(p)`$ does not depend on it. If p ≠ p′ then for small ϵ, ϵ′ the windows defining $`P^\epsilon_p`$ and $`P^{\epsilon'}_{p'}`$ are disjoint for
almost all i, so $`P^\epsilon_pP^{\epsilon'}_{p'}=0`$. Hence $`\sum_p\mu_F(p)\le\|F\|^2`$.

**Atoms.** For ϵ′ < ϵ, $`\|P^\epsilon_pF-P^{\epsilon'}_pF\|^2=\|P^\epsilon_pF\|^2-\|P^{\epsilon'}_pF\|^2`$. So $`F_p:=\lim_{\epsilon\to0}P^\epsilon_pF`$ exists in ℋ,
$`\|F_p\|^2=\mu_F(p)`$, and $`F_p\perp F_{p'}`$ for p ≠ p′. Let $`ℋ_p=\{W\inℋ:P_p^\epsilon W=W\text{ for all }\epsilon>0\}`$. Then $`F\mapsto F_p`$ is the orthogonal projection onto
ℋ<sub>p</sub>: clearly $`F_p\inℋ_p`$, and $`\langle F-P^\epsilon_pF,W\rangle=\langle F,W-P_p^\epsilon W\rangle=0`$ for $`W\inℋ_p`$. The spaces ℋ<sub>p</sub> are pairwise orthogonal. Let 𝒲 be
the closure of $`\sum_pℋ_p`$ and P<sub>𝒲</sub> the orthogonal projection onto it; so $`P_{𝒲}F=\sum_pF_p`$. We call F *light* if $`\mu_F=0`$, that is, if F⊥𝒲.

**Lemma 2.4.** If $`F=[F_i]`$ is light, then $`\lim_{\epsilon\to0}\lim_{𝒰}\sup_{|J|=R_i^\epsilon}\|P_JF_i\|=0`$.

*Proof.* The expression is non-increasing as ϵ ↓ 0. If the limit is > s > 0, there are sets $`A_1\supset A_2\supset\cdots`$ in 𝒰 with $`A_n\subset[n,\infty)`$ and for $`i\in A_n`$ an interval
$`J_i^{(n)}`$ of length $`R_i^{1/n}`$ with $`\|P_{J_i^{(n)}}F_i\|\ge s`$. For $`i\in A_n\setminus A_{n+1}`$ let x<sub>i</sub> be the centre of $`J_i^{(n)}`$, and $`p=[x_i]+𝔬`$. Let ϵ > 0 and $`n_0>1/\epsilon`$. Almost all i lie in
$`A_{n_0}`$, hence in some $`A_n\setminus A_{n+1}`$ with $`n\ge n_0`$, and then $`J_i^{(n)}\subset[x_i-R_i^\epsilon,x_i+R_i^\epsilon]`$. So $`\|P^\epsilon_pF\|\ge s`$ for all ϵ, a contradiction. □

**Lemma 2.5.** For M > 0 let $`\theta_M(z)=z`$ for $`|z|\le M`$ and $`\theta_M(z)=Mz/|z|`$ for $`|z|>M`$. If $`W=[W_i]\in𝒲`$, then $`\theta_M(W):=[\theta_M\circ W_i]\in𝒲`$. Consequently, if $`V=[V_i]`$ with
$`\|V_i\|_\infty\le M`$ for all i, then $`P_{𝒲}V`$ has a representative (W<sub>i</sub>) with $`\|W_i\|_\infty\le M`$.

*Proof.* θ<sub>M</sub> is a contraction of ℂ, so $`W\mapsto\theta_M(W)`$ is well defined and continuous on ℋ. Hence we may assume $`W=\sum_{k=1}^KW_k`$, $`W_k\inℋ_{p_k}`$. Choose representatives
$`x^{(k)}_i`$ of p<sub>k</sub> and write $`W_{k,i}(u)=e(x_i^{(k)}u)A_{k,i}(u)`$, $`A_k=[A_{k,i}]\inℋ_0`$. For $`A\inℂ^K`$ and $`z\in𝕋^K`$ (unit circle 𝕋) let $`\Theta(z,A)=\theta_M(\sum_kz_kA_k)`$. It is Lipschitz in z
with constant $`|A|_1=\sum|A_k|`$ in each variable. Let $`c_n(A)=\int_{𝕋^K}\Theta(z,A)z^{-n}dz`$, $`n\inℤ^K`$. The Fejér means
$`\Theta_L(z,A)=\sum_{|n_k|<L}\prod_k(1-|n_k|/L)\,c_n(A)z^n`$ satisfy $`|\Theta_L-\Theta|\le\delta_L|A|_1`$ with $`\delta_L\to0`$ (δ<sub>L</sub> depends on K, L only). Take $`A=(A_{k,i}(u))_k`$, $`z=(e(x_i^{(k)}u))_k`$: it follows that
$`\theta_M(W)`$ is the limit in ℋ of finite linear combinations of the elements
```math
\bigl[e\bigl((n_1x_i^{(1)}+\dots+n_Kx_i^{(K)})u\bigr)\,c_n(A_{1,i}(u),\dots,A_{K,i}(u))\bigr] .
```
Each of these is in $`ℋ_{n_1p_1+\dots+n_Kp_K}`$ if $`[c_n(A_{1,i},\dots,A_{K,i})]\inℋ_0`$. The function $`c_n:ℂ^K\toℂ`$ is Lipschitz and $`c_n(0)=0`$. So it remains to see that ℋ<sub>0</sub> is
stable under such functions. This follows from the characterization
```math
W\inℋ_0\iff\lim_{𝒰}\sup_{|t|\le R_i^{-\epsilon}}\|W_i(\cdot+t)-W_i\|=0\text{ for every }\epsilon>0 .
```
Here "⇒" holds since $`W=P_0^{\epsilon/2}W`$ and $`|e(\xi t)-1|\le2\pi R_i^{-\epsilon/2}`$ for $`|\xi|\le R_i^{\epsilon/2}`$, $`|t|\le R_i^{-\epsilon}`$. For "$`\Leftarrow`$" average
$`\|W_i(\cdot+t)-W_i\|^2=\int|\hat W_i(\xi)|^2|e(\xi t)-1|^2d\xi`$ over $`|t|\le t_0=R_i^{-\epsilon}`$; the average of $`|e(\xi t)-1|^2`$ is $`2-2\frac{\sin2\pi\xi t_0}{2\pi\xi t_0}\ge1`$ for $`|\xi|\ge1/t_0`$, so
$`\|W-P^\epsilon_0W\|=0`$.

For the last assertion let $`W=P_{𝒲}V`$. As $`\theta_M(V)=V`$ and θ<sub>M</sub> is a contraction, $`\|V-\theta_M(W)\|\le\|V-W\|=\mathrm{dist}(V,𝒲)`$. As $`\theta_M(W)\in𝒲`$, uniqueness of the nearest point
gives $`W=\theta_M(W)`$. □

**Proposition 2.6.** Let ω<sub>i</sub> be measurable with $`|\omega_i|\le1_E`$, let $`F=[F_i]\inℋ`$ be light, and suppose that there are intervals I<sub>i</sub> with $`|I_i|\le R_i`$ and $`F_i\in I_i`$. Then
$`\lim_{𝒰}\Lambda_{\omega_i}(F_i,G_i,H_i)=0`$ for all bounded sequences $`(G_i),(H_i)`$ in L<sup>2</sup>.

*Proof.* Let ξ<sub>i</sub> be the centre of I<sub>i</sub>. Replacing F<sub>i</sub>, ω<sub>i</sub>, H<sub>i</sub> by $`e(-\xi_iu)F_i(u)`$, $`e(\xi_i\alpha(y))\omega_i(y)`$, $`e(\xi_ix)H_i(x)`$ we may assume $`I_i=[-R_i,R_i]`$. We may also assume that all
$`\|G_i\|,\|H_i\|\le1`$. Fix Schwartz functions $`\psi_i=R_i\psi(R_i\cdot)`$ with ψ̂ real, $`\hat\psi=1`$ on $`[-1,1]`$ and $`\hat\psi=0`$ off $`[-2,2]`$; then $`\|\psi_i\|_1\le C`$, $`\|\psi_i'\|_1\le CR_i`$. Convolution with ψ<sub>i</sub> defines an
operator Ψ on ℋ that is self-adjoint and commutes with all $`P_p^\epsilon`$, hence with P<sub>𝒲</sub>; and ΨF = F. We write Λ for the limit form of the $`\Lambda_{\omega_i}`$.

*The dual function.* Let
```math
V_i(u)=\overline{\int\omega_i(y)G_i(u-\alpha(y)+y)H_i(u-\alpha(y))\,dy} ,\quad\text{so that}\quad\Lambda_{\omega_i}(F',G_i,H_i)=\langle F',V_i\rangle\quad(F'\in L^2).
```
By (2.2) $`\|V_i\|\le|E|^{1/2}`$, and by Lemma 2.1 (with X = F′ arbitrary in $`L^1\cap L^2`$) $`\|V_i\|_\infty\le C_a`$. *This boundedness is the place where a ≠ 0 is needed.* Let $`V=[V_i]`$,
$`\tilde V=\Psi V`$ and $`U=\tilde V-P_{𝒲}\tilde V`$. We claim U = 0. Given the claim, $`\tilde V\in𝒲`$, and as F⊥𝒲
```math
\Lambda(F,G,H)=\langle F,V\rangle=\langle\Psi F,V\rangle=\langle F,\tilde V\rangle=0 .
```

*Proof of the claim.* V and, by Lemma 2.5, $`P_{𝒲}V`$ have representatives bounded by C<sub>a</sub>. Since $`\tilde V=\Psi V`$ and $`P_{𝒲}\tilde V=\Psi P_{𝒲}V`$, U has a representative $`U_i=\psi_i*U_i^0`$ with $`|U_i^0|\le2C_a`$, and
the same holds for $`U^\sharp:=\Psi U`$, $`U_i^\sharp=\psi_i*U_i`$. So $`U^\sharp_i`$ is smooth, $`|U_i^\sharp|\le C`$, $`|(U_i^\sharp)'|\le CR_i`$, $`\|U^\sharp_i\|\le C`$ for almost all i. Also U is light by definition, and so is U<sup>♯</sup>, because
$`\|P_p^\epsilon\Psi U\|\le C\|P_p^\epsilon U\|`$. As $`U\perp P_{𝒲}\tilde V`$,
```math
\|U\|^2=\langle U,\tilde V\rangle=\langle\Psi U,V\rangle=\Lambda(U^\sharp,G,H) .
```
Let M ≥ 1 and $`G_i^M=G_i1_{|G_i|\le M}`$. Since $`\|G_i-G_i^M\|_1\le1/M`$, Lemma 2.1 gives $`|\Lambda_{\omega_i}(U_i^\sharp,G_i-G_i^M,H_i)|\le C/M`$. For fixed M and κ > 0 take $`\eta=\eta(\kappa,M')`$ from Proposition 2.3, with
$`M'=\max(M,C)`$. By Lemma 2.4 there is $`\epsilon\in(0,1)`$ with $`\sup_{|J|=R_i^\epsilon}\|P_JU_i^\sharp\|\le\eta`$ for almost all i. So Proposition 2.3 gives $`|\Lambda_{\omega_i}(U_i^\sharp,G_i^M,H_i)|\le\kappa`$ for almost all i. Hence
$`\|U\|^2\le C/M+\kappa`$ for all M, κ, and U = 0. □

### 2.5 A discrete inequality and its near-extremizers

**Lemma 2.7.** Let Γ be a totally ordered real vector space, $`a\inℝ\setminus\{0,1\}`$, and let $`f,g,h,\rho:\Gamma\to[0,\infty)`$ have $`\ell^2(\Gamma)`$-norm at most 1, f and g with finite support. Let
```math
S=\sum_{p,q\in\Gamma}f(p)g(q)h(-p-q)\rho(ap+q).
```
Then S ≤ 1. If $`S\ge1-\delta`$, $`0<\delta\le10^{-6}`$, then there are $`p_0,q_0\in\Gamma`$ such that $`f(p_0)^2`$, $`g(q_0)^2`$, $`h(-p_0-q_0)^2`$ are all $`\ge1-16\,\delta^{1/4}`$.

*Proof.* Let $`\mu=f^2,\gamma=g^2,\nu=h^2,\sigma=\rho^2`$; we also write $`\mu(A)=\sum_{p\in A}\mu(p)`$ etc. Any two of the four elements $`p,\ q,\ -p-q,\ ap+q`$ determine p and q, because $`a\ne0,1`$. Hence each of the six products
```math
\mu(p)\gamma(q),\ \nu(-p-q)\sigma(ap+q);\quad\mu(p)\nu(-p-q),\ \gamma(q)\sigma(ap+q);\quad\gamma(q)\nu(-p-q),\ \mu(p)\sigma(ap+q)
```
has sum at most 1 over $`(p,q)\in\Gamma^2`$. The six products form three complementary pairs $`(m_1,m_2)`$, and $`\sqrt{m_1m_2}`$ is for each pair the summand $`s(p,q)`$ of S. So S ≤ 1, and if $`S\ge1-\delta`$ then
$`\sum(\sqrt{m_1}-\sqrt{m_2})^2\le2-2S\le2\delta`$ and $`\sum|m_1-s|=\sum\sqrt{m_1}|\sqrt{m_1}-\sqrt{m_2}|\le\sqrt{2\delta}`$; likewise for m<sub>2</sub>. Thus any two of the six products differ by at most
$`e_1:=2\sqrt{2\delta}`$ in $`\ell^1(\Gamma^2)`$. Comparing the first with the third, and the first with the fifth product,
```math
\sum_p\mu(p)\,\|\gamma-\nu(-p-\cdot)\|_{\ell^1}\le e_1,\qquad\sum_q\gamma(q)\,\|\mu-\nu(-q-\cdot)\|_{\ell^1}\le e_1 .\qquad(2.12)
```
Also $`S\le\|f\|_2`$, so $`\mu(\Gamma)\ge(1-\delta)^2\ge1-2\delta`$, and the same for γ. Let $`k=2\sqrt{e_1}`$; then $`k\le\frac18`$. Let T<sub>μ</sub> be the set of $`p\in\mathrm{supp}\,\mu`$ with
$`\|\gamma-\nu(-p-\cdot)\|_1\le\sqrt{e_1}`$ and T<sub>γ</sub> the set of $`q\in\mathrm{supp}\,\gamma`$ with $`\|\mu-\nu(-q-\cdot)\|_1\le\sqrt{e_1}`$. By (2.12) $`\mu(\Gamma\setminus T_\mu)\le\sqrt{e_1}`$, $`\gamma(\Gamma\setminus T_\gamma)\le\sqrt{e_1}`$.

Let x<sub>−</sub> be the least $`x\in\mathrm{supp}\,\mu`$ with $`\mu(\{p\le x\})\ge k`$ and x<sub>+</sub> the largest with $`\mu(\{p\ge x\})\ge k`$. Then $`\mu(\{p<x_-\})<k`$, $`\mu(\{p>x_+\})<k`$ and $`x_-\le x_+`$ (as
$`\mu(\{p\ge x_-\})>1-2\delta-k\ge k`$). Define $`y_-\le y_+`$ in the same way for γ.

*Claim: $`x_-=x_+`$ or $`y_-=y_+`$.* Suppose not. The two statements (2.12) are symmetric in $`(p,\mu),(q,\gamma)`$, so we may assume $`x_+-x_-\ge y_+-y_->0`$. Since $`k>\sqrt{e_1}`$ there are $`p,p'\in T_\mu`$ with $`p\le x_-`$, $`p'\ge x_+`$. Let
$`d=p'-p\ge y_+-y_-`$. As $`\nu(-p'-q)=\nu(-p-(q+d))`$,
```math
\sum_q|\gamma(q)-\gamma(q+d)|\le\|\gamma-\nu(-p'-\cdot)\|_1+\|\nu(-p-\cdot)-\gamma\|_1\le2\sqrt{e_1}=k .
```
So $`|\gamma(A)-\gamma(A+d)|\le k`$ for all A ⊂ Γ. For $`A=\{q>y_-\}`$ we have $`A+d\subset\{q>y_+\}`$, so $`\gamma(\{q>y_-\})\le2k`$. For $`A=\{q<y_+\}`$ we have $`A-d\subset\{q<y_-\}`$, so $`\gamma(\{q<y_+\})\le2k`$. As $`y_-<y_+`$, these two
sets cover Γ, and $`\gamma(\Gamma)\le4k\le\frac12<1-2\delta`$, a contradiction.

By symmetry let $`x_-=x_+=:p_0`$. Then $`\mu(p_0)\ge1-2\delta-2k`$. Take $`q_0\in T_\gamma`$. Then $`\nu(-q_0-p_0)\ge\mu(p_0)-\sqrt{e_1}\ge1-2\delta-\frac52k`$. As $`\mu(p_0)>\sqrt{e_1}`$, $`p_0\in T_\mu`$, so $`\gamma(q_0)\ge\nu(-p_0-q_0)-\sqrt{e_1}\ge1-2\delta-3k`$.
Finally $`2\delta+3k=2\delta+6\cdot(2\sqrt2)^{1/2}\delta^{1/4}\le16\delta^{1/4}`$. □

For a = 0 the lemma is false ($`g=\rho=2^{-1/2}(1_{\{0\}}+1_{\{d\}})`$ and f the normalized indicator of a long progression with difference d); this is the main point where a ≠ 0 enters.

### 2.6 One step

**Lemma 2.8 (dominated case).** Let $`0<c\le1`$. There are $`\delta_*=\delta_*(a,c)\in(0,\frac1{100})`$ and $`c_0=c_0(a)\in(0,\frac1{10}]`$, and for every $`w_0\in(0,1]`$ there is $`R_1=R_1(c,w_0)`$ (depending also on E, α), such that the following holds. Let $`\pi=(I,J)`$ be a pair,
$`R=|\pi|\ge R_1`$, $`w=w(\pi)\ge w_0`$, $`\lambda=\lambda(\pi)\ge c`$. Assume

1. $`\|\Lambda\|_{\pi'}\le(1+\delta_*)\lambda\,w(\pi')+\delta_*cw_0`$ for all π′ ⊂ π with $`|\pi'|\le R^{1/2}`$;
2. there are unit vectors F ∈ I, G ∈ J, H with $`|\Lambda(F,G,H)|\ge(1-R^{-1})\|\Lambda\|_\pi`$, and $`\xi_0\in I`$, $`\eta_0\in J`$ such that, with $`\zeta_0=-\xi_0-\eta_0`$, the intervals of radius $`Q_0:=R^{1/10}`$ about $`\xi_0,\eta_0,\zeta_0`$ carry at least $`1-\delta_*`$ of
$`\int|\hat F|^2`$, $`\int|\hat G|^2`$, $`\int|\hat H|^2`$ respectively.

Then there is π′ ⊂ π with $`|\pi'|\le R^{1/2}`$ and $`\|\Lambda\|_{\pi'}\ge(1-R^{-c_0})\|\Lambda\|_\pi`$.

*Proof.* "R large" means $`R\ge R_1(c,w_0)`$. Let $`n_0=a\xi_0+\eta_0`$ and for points $`\xi,\eta,\zeta=-\xi-\eta,n=a\xi+\eta`$ let $`\xi',\eta',\zeta',n'`$ be the differences to $`\xi_0,\eta_0,\zeta_0,n_0`$. So $`\xi'+\eta'+\zeta'=0`$, $`n'=a\xi'+\eta'`$. For Q > 0 let
```math
\delta(Q)=\int_{|\xi'|>Q}|\hat F|^2+\int_{|\eta'|>Q}|\hat G|^2+\int_{|\zeta'|>Q}|\hat H|^2,\qquad \delta(Q)\le3\delta_*\quad(Q\ge Q_0),
```
let $`F_Q,G_Q,H_Q`$ be the projections of $`F,G,H`$ to the windows $`|\xi'|\le Q`$, $`|\eta'|\le Q`$, $`|\zeta'|\le Q`$, and let $`\pi_Q=(I\cap[\xi_0-Q,\xi_0+Q],J\cap[\eta_0-Q,\eta_0+Q])`$. For $`Q\le R^{1/2}/2`$ we have $`|\pi_Q|\le R^{1/2}`$. Let
$`\mathrm{Err}(Q)=|\Lambda(F,G,H)-\Lambda(F_Q,G_Q,H_Q)|`$; it is at most the integral of $`|\hat F(\xi)\hat G(\eta)\hat H(\zeta)B(\xi,n)|`$ over $`\{\max(|\xi'|,|\eta'|,|\zeta'|)>Q\}`$.

(i) If one of $`|\xi'|,|\eta'|,|\zeta'|`$ is > Q then two of them are > Q/2. By (2.6), applied to the functions restricted to the tails, and $`xy+yz+zx\le x^2+y^2+z^2`$,
```math
\mathrm{Err}(Q)\le w\,\delta(Q/2).\qquad(2.13)
```
Let $`Q=2Q_0`$. By assumptions 1, 2 and (2.13), $`(1-R^{-1})\lambda w\le(1+\delta_*)\lambda w(\pi_{2Q_0})+\delta_*cw_0+3\delta_*w`$. Divide by $`\lambda w\ge cw`$ and use $`w(\pi_{2Q_0})\le w`$: for R large $`w(\pi_{2Q_0})\ge(1-6\delta_*/c)w`$. Since $`2N_{\pi_{2Q_0}}\subset[n_0-4(1+|a|)Q_0,n_0+4(1+|a|)Q_0]`$, there is
$`\xi_1\in I`$ with $`\int_{|n'|\le4(1+|a|)Q_0}|B(\xi_1,n)|^2dn\ge(1-13\delta_*/c)w^2`$. By Lemma 2.2 with $`S=R^{1/100}`$, m = 300, and since $`w\ge w_0`$, for R large every ξ ∈ I satisfies $`\int_{|n'|\le5(1+|a|)Q_0}|B(\xi,n)|^2dn\ge(1-14\delta_*/c)w^2`$. The integral of $`|B(\xi,n)|^2`$ over
2N<sub>π</sub> is ≤ w<sup>2</sup>, and for R large 2N<sub>π</sub> contains the interval $`|n'|\le5(1+|a|)Q_0`$, because $`n_0\in N_\pi`$ and $`|N_\pi|\ge\min(1,|a|)R`$. Hence
```math
\int_{n\in2N_\pi,\ |n'|>5(1+|a|)Q_0}|B(\xi,n)|^2dn\le\frac{14\delta_*}c\,w^2\qquad(\xi\in I).\qquad(2.14)
```

(ii) Let $`m_a=\min(1,|a|,|a-1|)`$, $`M_a=\max(1,|a|,|a-1|)`$, $`c_a=m_a/(4M_a)\le\frac14`$ and $`Q_1=5(1+|a|)Q_0/c_a`$. Let $`Q_1\le Q\le R^{1/2}/2`$. We split the region $`\max(|\xi'|,|\eta'|,|\zeta'|)>Q`$ according to the size of n′. Where $`|n'|>c_aQ`$, (2.6) and (2.14) and the argument for
(2.13) give a contribution $`\le(14\delta_*/c)^{1/2}w\,\delta(Q/2)`$. Where $`|n'|\le c_aQ`$, we use $`\eta'=n'-a\xi'`$, $`\zeta'=(a-1)\xi'-n'`$: since one of the three offsets is > Q, $`|\xi'|\ge\frac{3Q}{4M_a}=\frac{3c_aQ}{m_a}`$, hence $`|\eta'|,|\zeta'|\ge3c_aQ-c_aQ>c_aQ`$. So all
three offsets are $`>c_aQ`$ and the contribution is at most $`w\,\delta(c_aQ)^{3/2}\le w(3\delta_*)^{1/2}\delta(c_aQ)`$. *(Here both a ≠ 0 and a ≠ 1 are used.)* Together, as $`c_a\le\frac12`$,
```math
\mathrm{Err}(Q)\le w\bigl[(14\delta_*/c)^{1/2}+(3\delta_*)^{1/2}\bigr]\delta(c_aQ).
```
On the other hand $`\|F_Q\|\|G_Q\|\|H_Q\|\le(1-\frac13\delta(Q))^{1/2}\le1-\frac16\delta(Q)`$, so
```math
(1-R^{-1})\|\Lambda\|_\pi\le\|\Lambda\|_{\pi_Q}(1-\tfrac16\delta(Q))+\mathrm{Err}(Q)\le\|\Lambda\|_\pi(1-\tfrac16\delta(Q))+\mathrm{Err}(Q).
```
As $`\|\Lambda\|_\pi=\lambda w\ge cw`$, this gives $`\delta(Q)\le6R^{-1}+\frac6c\bigl[(14\delta_*/c)^{1/2}+(3\delta_*)^{1/2}\bigr]\delta(c_aQ)`$. Now we fix $`\delta_*=\delta_*(a,c)`$ so small that
```math
\delta(Q)\le6R^{-1}+\tfrac14\delta(c_aQ)\qquad(Q_1\le Q\le R^{1/2}/2).
```

(iii) Apply this to $`Q=c_a^{-j}Q_1`$, $`j=0,1,\dots,j_1`$, where j<sub>1</sub> is the largest j with $`c_a^{-j}Q_1\le R^{1/2}/4`$; note $`c_aQ_1\ge Q_0`$. Then $`Q_2:=c_a^{-j_1}Q_1`$ satisfies $`\delta(Q_2)\le4^{-j_1}+8R^{-1}`$, and $`j_1\ge0.3\log R/\log(1/c_a)`$ for R large. So there is $`c_0=c_0(a)\in(0,\frac1{10}]`$ with
$`\delta(Q_2)\le R^{-2c_0}`$ for R large. With $`Q=2Q_2\le R^{1/2}/2`$, (2.13) gives
```math
\|\Lambda\|_{\pi_Q}\ge|\Lambda(F_Q,G_Q,H_Q)|\ge(1-R^{-1})\|\Lambda\|_\pi-wR^{-2c_0}\ge\bigl(1-R^{-1}-\tfrac1cR^{-2c_0}\bigr)\|\Lambda\|_\pi\ge(1-R^{-c_0})\|\Lambda\|_\pi .\ \square
```

**Proposition 2.9 (one step).** Let $`0<c\le1`$. There is $`\delta_0=\delta_0(a,c)\in(0,1)`$, and for every $`w_0\in(0,1]`$ there are $`R_*=R_*(c,w_0)\ge2`$ and $`w_1=w_1(c,w_0)\in(0,1]`$ (depending also on $`E,\alpha,\omega`$), such that the following holds. If $`\lambda(\pi)\ge c`$,
$`w(\pi)\ge w_0`$ and $`|\pi|\ge R_*`$, then there is π′ ⊂ π with $`|\pi'|\le|\pi|^{1/2}`$ and

* (I) $`\|\Lambda\|_{\pi'}\ge(1-|\pi|^{-c_0})\|\Lambda\|_\pi`$ with $`c_0=c_0(a)`$ from Lemma 2.8, or
* (II) $`\lambda(\pi')\ge(1+\delta_0)\lambda(\pi)`$ and $`w(\pi')\ge w_1`$.

*Proof.* Let $`\delta_*=\delta_*(a,c)`$ be as in Lemma 2.8 and choose $`\delta_0\in(0,10^{-7}]`$ with $`\delta_0\le\delta_*`$ and $`16(2\delta_0)^{1/4}\le\delta_*/2`$. Suppose the statement fails for some w<sub>0</sub>. Then for every i ≥ 1 there is a pair $`\pi_i=(I_i,J_i)`$ with
$`\lambda(\pi_i)\ge c`$, $`w(\pi_i)\ge w_0`$, $`R_i:=|\pi_i|\ge i+1`$ such that no $`\pi'\subset\pi_i`$ with $`|\pi'|\le R_i^{1/2}`$ satisfies (I), or (II) with $`w_1=1/i`$. So for each such π′ either $`w(\pi')<1/i`$ or $`\|\Lambda\|_{\pi'}<(1+\delta_0)\lambda(\pi_i)w(\pi')`$; since
$`\|\Lambda\|_{\pi'}\le w(\pi')`$, in both cases
```math
\|\Lambda\|_{\pi'}\le(1+\delta_0)\lambda(\pi_i)w(\pi')+\tfrac1i\qquad(\pi'\subset\pi_i,\ |\pi'|\le R_i^{1/2}).\qquad(2.15)
```
Take unit vectors $`F_i\in I_i`$, $`G_i\in J_i`$, H<sub>i</sub> with $`|\Lambda(F_i,G_i,H_i)|\ge(1-R_i^{-1})\|\Lambda\|_{\pi_i}`$. We use the notation of 2.4 for the sequence R<sub>i</sub> and the constant sequence of weights ω, and put $`F=[F_i]`$, $`G=[G_i]`$, $`H=[H_i]`$,
$`\lambda=\lim_{𝒰}\lambda(\pi_i)\ge c`$, $`w=\lim_{𝒰}w(\pi_i)\ge w_0`$. So $`|\Lambda(F,G,H)|=\lambda w`$.

*Step 1: only atoms matter.* The projections $`P_{I_i}`$ define an operator on ℋ that commutes with all $`P_p^\epsilon`$ and fixes F. So it fixes F<sub>p</sub> and $`F-P_{𝒲}F`$, and Proposition 2.6 applies to $`F-P_{𝒲}F`$. Hence $`\Lambda(F,G,H)=\sum_p\Lambda(F_p,G,H)`$, where
p runs over the countable set $`𝒜_F=\{\mu_F>0\}`$ and the sum converges by (2.2).

Next, *$`\Lambda(F_p,G',H)=0`$ if G′ is light and has a representative $`G'_i\in J_i`$.* Indeed, let $`\epsilon\in(0,1)`$, let (x<sub>i</sub>) represent p, $`F'_i=P_{[x_i-R_i^\epsilon,x_i+R_i^\epsilon]}F_i`$ and cut J<sub>i</sub> into at most $`R_i+1`$ consecutive intervals $`K_{i,m}`$ of
length at most $`R_i^\epsilon`$, all but one of length equal to $`R_i^\epsilon`$. For $`\hat F'(\xi)\hat G'(\eta)\hat H(\zeta)\ne0`$, $`\eta\in K_{i,m}`$ we have $`\zeta=-\xi-\eta\in L_{i,m}:=-x_i-K_{i,m}+[-R_i^\epsilon,R_i^\epsilon]`$ and $`a\xi+\eta\in N_{i,m}:=ax_i+K_{i,m}+[-|a|R_i^\epsilon,|a|R_i^\epsilon]`$. So by (2.6)
```math
|\Lambda(F'_i,G'_i,H_i)|\le\sum_mw_{i,m}\|P_{K_{i,m}}G'_i\|\,\|P_{L_{i,m}}H_i\|,\qquad w_{i,m}=\sup_{|\xi-x_i|\le R_i^\epsilon}\|1_{N_{i,m}}B(\xi,\cdot)\| .
```
By Lemma 2.2 (with $`R=S=R_i^\epsilon`$ and m there so large that the error is $`\le R_i^{-2}`$) $`w_{i,m}\le\|1_{N_{i,m}+[-R_i^\epsilon,R_i^\epsilon]}B(x_i,\cdot)\|+R_i^{-2}`$ for large i. The intervals $`N_{i,m}+[-R_i^\epsilon,R_i^\epsilon]`$ and the intervals $`L_{i,m}`$ (m varying) have
overlap bounded in terms of a. So $`\sum_mw_{i,m}^2\le C`$, $`\sum_m\|P_{L_{i,m}}H_i\|^2\le C`$, and $`|\Lambda(F'_i,G'_i,H_i)|\le C\max_m\|P_{K_{i,m}}G'_i\|`$ with $`C=C(a)`$. By Lemma 2.4 the right side has a limit along 𝒰 that tends to 0 as ϵ → 0, while $`[F'_i]=P_p^\epsilon F\to F_p`$.
This proves the claim.

Apply the claim to $`G'=G-P_{𝒲}G`$. It follows that $`\Lambda(F_p,G,H)=\sum_q\Lambda(F_p,G_q,H)`$, q running over the countable set $`𝒜_G=\{\mu_G>0\}`$. Finally, if $`(x_i),(y_i)`$ represent p, q, then for every ϵ > 0 and almost all i only the frequencies of H<sub>i</sub> within $`2R_i^\epsilon\le R_i^{2\epsilon}`$ of
$`-x_i-y_i`$ matter in $`\Lambda(P_p^\epsilon F,P_q^\epsilon G,H)`$. So $`\Lambda(P_p^\epsilon F,P_q^\epsilon G,H)=\Lambda(P_p^\epsilon F,P_q^\epsilon G,P_{-p-q}^{2\epsilon}H)`$, and ϵ → 0 gives $`\Lambda(F_p,G_q,H)=\Lambda(F_p,G_q,H_{-p-q})`$. Altogether
```math
\Lambda(F,G,H)=\sum_{p\in𝒜_F}\sum_{q\in𝒜_G}\Lambda(F_p,G_q,H_{-p-q}).\qquad(2.16)
```

*Step 2: the discrete inequality.* Let $`p\in𝒜_F`$, $`q\in𝒜_G`$. Representatives can be chosen with $`x_i\in I_i`$, $`y_i\in J_i`$: since $`P_p^\epsilon F\ne0`$ and $`F_i\in I_i`$, the distance of any representative to I<sub>i</sub> is $`\le R_i^\epsilon`$ for almost all i, for every
ϵ > 0. Let $`n_i=ax_i+y_i\in N_{\pi_i}`$. Fix points $`\xi_i^*\in I_i`$ and let $`b=[b_i]\inℋ`$, $`\hat b_i=1_{2N_{\pi_i}}B(\xi_i^*,\cdot)`$, $`\sigma=\mu_b`$. Then
```math
\sum_{n\in\Gamma}\sigma(n)\le\|b\|^2\le w^2 .
```
For $`0<\epsilon<\frac14`$ let $`\pi_i'=(I_i\cap[x_i-R_i^\epsilon,x_i+R_i^\epsilon],J_i\cap[y_i-R_i^\epsilon,y_i+R_i^\epsilon])`$. For i large $`|\pi_i'|\le R_i^{1/2}`$, and $`2N_{\pi_i'}\subset[n_i-2(1+|a|)R_i^\epsilon,n_i+2(1+|a|)R_i^\epsilon]`$. By Lemma 2.2 with $`S=R_i^\epsilon`$, $`R=R_i`$ and large m,
```math
w(\pi'_i)\le\|1_{\{|\nu-n_i|\le3(1+|a|)R_i^\epsilon\}}B(\xi_i^*,\nu)\|_{L^2(d\nu)}+R_i^{-1}\qquad(i\text{ large}).
```
As $`n_i\in N_{\pi_i}`$ and $`|N_{\pi_i}|\ge\min(1,|a|)R_i`$, for large i the interval $`|\nu-n_i|\le3(1+|a|)R_i^\epsilon`$ is contained in $`2N_{\pi_i}`$. So $`\lim_{𝒰}w(\pi_i')\le\|P^{2\epsilon}_{ap+q}b\|`$. With (2.15),
```math
|\Lambda(P_p^\epsilon F,P_q^\epsilon G,P_{-p-q}^{2\epsilon}H)|\le(1+\delta_0)\lambda\,\|P^{2\epsilon}_{ap+q}b\|\,\|P_p^\epsilon F\|\,\|P_q^\epsilon G\|\,\|P_{-p-q}^{2\epsilon}H\| ,
```
and ϵ → 0 gives $`|\Lambda(F_p,G_q,H_{-p-q})|\le(1+\delta_0)\lambda\,\sigma(ap+q)^{1/2}\mu_F(p)^{1/2}\mu_G(q)^{1/2}\mu_H(-p-q)^{1/2}`$. Let $`f=\mu_F^{1/2}`$, $`g=\mu_G^{1/2}`$, $`h=\mu_H^{1/2}`$, $`\rho=\sigma^{1/2}/w`$; their ℓ<sup>2</sup>-norms are ≤ 1. By (2.16)
$`\lambda w\le(1+\delta_0)\lambda w\sum_{p,q}f(p)g(q)h(-p-q)\rho(ap+q)`$, that is,
```math
\sum_{p,q}f(p)g(q)h(-p-q)\rho(ap+q)\ge(1+\delta_0)^{-1}\ge1-\delta_0 .
```
We may restrict p, q to finite sets so that the sum is still $`\ge1-2\delta_0`$. By Lemma 2.7 there are $`p_0,q_0`$ with $`\mu_F(p_0),\mu_G(q_0),\mu_H(-p_0-q_0)\ge1-\delta_*/2`$.

*Step 3: end of the proof.* Take representatives $`x_i\in I_i`$ of p<sub>0</sub> and $`y_i\in J_i`$ of q<sub>0</sub>. Since $`\|P^\epsilon_{p_0}F\|^2\ge\mu_F(p_0)`$ etc., for almost all i the intervals of radius $`R_i^{1/10}`$ about $`x_i,y_i,-x_i-y_i`$ carry at least $`1-\delta_*`$ of the energy of $`F_i,G_i,H_i`$. So for almost all i
assumption 2 of Lemma 2.8 holds for $`\pi=\pi_i`$, $`\xi_0=x_i`$, $`\eta_0=y_i`$, and assumption 1 holds by (2.15), as $`\delta_0\le\delta_*`$ and $`1/i\le\delta_*cw_0`$ for i large. As $`R_i\to\infty`$, Lemma 2.8 gives for some i a pair $`\pi'\subset\pi_i`$, $`|\pi'|\le R_i^{1/2}`$, with (I). This is a contradiction. □

### 2.7 End of the proof of Theorem A'

**Lemma 2.10.** Suppose $`\sup\{|\Lambda(F,G,H)|:\|F\|,\|G\|,\|H\|\le1,\hat F=0\text{ on }(-N,N)\}`$ does not tend to 0 as N → ∞. Then there is $`c\in(0,1]`$ such that for every N<sub>0</sub> there is a pair $`\pi=(I,J)`$ with $`I\cap(-N_0,N_0)=\emptyset`$ and $`\|\Lambda\|_\pi\ge c`$.

*Proof.* The supremum is non-increasing in N; let it be $`\ge4c_1>0`$ for all N. By Lemma 2.2 with ξ = 0, κ in the role of the frequency, $`S=\frac12|\kappa|^{1/4}`$ and m = 5 (applied to two half-lines),
```math
\varrho(N):=\sup_{|\xi|\ge N}\Bigl(\int_{|n|>|\xi|^{1/4}}|B(\xi,n)|^2dn\Bigr)^{1/2}\longrightarrow0\qquad(N\to\infty),
```
because $`B(0,\cdot)\in L^2`$. Let $`\Lambda^\circ(F,G,H)`$ be the right side of (2.5) with the integration restricted to $`|a\xi+\eta|\le|\xi|^{1/4}`$. By (2.6) $`|\Lambda-\Lambda^\circ|\le\varrho(N)\|F\|\|G\|\|H\|`$ if $`\hat F=0`$ on $`(-N,N)`$. Let $`N=2^{j_0}\ge N_0`$ be so large that $`\varrho(N)\le c_1`$, and
choose unit vectors with $`\hat F=0`$ on $`(-N,N)`$, $`|\Lambda(F,G,H)|\ge3c_1`$; so $`|\Lambda^\circ(F,G,H)|\ge2c_1`$. Divide each set $`\{2^j\le|\xi|<2^{j+1}\}`$, $`j\ge j_0`$, into intervals I<sub>k</sub> of lengths between $`\frac12 2^{j/4}`$ and $`2^{j/4}`$. If $`\xi\in I_k`$ and $`|a\xi+\eta|\le|\xi|^{1/4}`$ then
$`\eta\in J_k:=-aI_k+[-2\cdot2^{j/4},2\cdot2^{j/4}]`$. As a ≠ 0, for N large the intervals J<sub>k</sub> have overlap at most C(a). Hence
```math
2c_1\le\sum_k|\Lambda^\circ(P_{I_k}F,P_{J_k}G,H)|,\qquad\sum_k\|P_{I_k}F\|\,\|P_{J_k}G\|\le C(a)^{1/2}.
```
So for some k, $`|\Lambda^\circ(P_{I_k}F,P_{J_k}G,H)|\ge2c\,\|P_{I_k}F\|\|P_{J_k}G\|>0`$ with $`c=c_1C(a)^{-1/2}`$. If N is also so large that $`\varrho(N)\le c`$, we get $`|\Lambda(P_{I_k}F,P_{J_k}G,H)|\ge c\|P_{I_k}F\|\|P_{J_k}G\|`$, i.e. $`\|\Lambda\|_{(I_k,J_k)}\ge c`$. □

**Conclusion.** Suppose the first assertion of Theorem A' fails for ω as in (2.4), and let c be as in Lemma 2.10. Let $`\delta_0=\delta_0(a,c/2)`$ and let $`R_*(\cdot)=R_*(c/2,\cdot)`$, $`w_1(\cdot)=w_1(c/2,\cdot)`$ be the functions of w<sub>0</sub> from Proposition 2.9. Let j<sub>\*</sub> be an integer with $`(1+\delta_0)^{j_*}c/2>1`$. Define
```math
b_0=c,\qquad b_{j+1}=\min\bigl(b_j,\tfrac c2w_1(b_j/2)\bigr),\qquad R_0=\max\bigl(R',R_*(b_0/2),\dots,R_*(b_{j_*}/2)\bigr),
```
where R′ ≥ 2 depends on a only and is such that $`\sum_{k\ge0}(R')^{-c_02^k}\le\frac12`$. All these numbers do not depend on N<sub>0</sub> below.

Let $`N_0\ge1`$ and let $`\pi_0=(I_0,J_0)`$ be as in Lemma 2.10. So $`\lambda(\pi_0)\ge\|\Lambda\|_{\pi_0}\ge c`$ by (2.7). As long as $`|\pi_k|\ge R_0`$ and Proposition 2.9 is applicable (with c/2 in place of c) let $`\pi_{k+1}\subset\pi_k`$ be the pair it gives. Then $`|\pi_{k+1}|\le|\pi_k|^{1/2}`$. If $`\pi_0,\dots,\pi_{k}`$ all have
$`|\cdot|\ge R_0`$, then $`|\pi_{k-i}|\ge R_0^{2^i}`$, so with $`\epsilon_i=|\pi_i|^{-c_0}`$ we have $`\prod_{i\le k}(1-\epsilon_i)\ge1-\sum_i\epsilon_i\ge\frac12`$. We show by induction: if j is the number of steps of type (II) (more precisely: steps in which (I) does not hold) among the first k steps, then
```math
\lambda(\pi_k)\ge(1+\delta_0)^jc\prod_{i< k}(1-\epsilon_i),\qquad\|\Lambda\|_{\pi_k}\ge b_j\prod_{i< k}(1-\epsilon_i),\qquad j< j_* .\qquad(2.17)
```
This is true for k = 0. Let it hold for k, and $`|\pi_k|\ge R_0`$. Then $`\lambda(\pi_k)\ge c/2`$ and $`w(\pi_k)\ge\|\Lambda\|_{\pi_k}\ge b_j/2`$, so Proposition 2.9 is applicable with $`w_0=b_j/2`$. If (I) holds, then $`\|\Lambda\|_{\pi_{k+1}}\ge(1-\epsilon_k)\|\Lambda\|_{\pi_k}`$, and since $`w(\pi_{k+1})\le w(\pi_k)`$ also
$`\lambda(\pi_{k+1})\ge(1-\epsilon_k)\lambda(\pi_k)`$. If not, (II) gives $`\lambda(\pi_{k+1})\ge(1+\delta_0)\lambda(\pi_k)`$ and $`\|\Lambda\|_{\pi_{k+1}}=\lambda(\pi_{k+1})w(\pi_{k+1})\ge\frac c2w_1(b_j/2)\ge b_{j+1}`$. So the two inequalities in (2.17) hold for k+1; and as $`\lambda(\pi_{k+1})\le1`$, the first one gives
$`(1+\delta_0)^{j}c/2\le1`$ for the new j, so $`j<j_*`$.

As the lengths decrease, we reach a pair $`\pi_K=(I_K,J_K)`$ with $`|\pi_K|<R_0`$, $`I_K\cap(-N_0,N_0)=\emptyset`$ and $`\|\Lambda\|_{\pi_K}\ge b:=\frac12b_{j_*}>0`$. But by (2.7), (2.6)
```math
b\le\|\Lambda\|_{\pi_K}\le w(\pi_K)\le\bigl(2(1+|a|)R_0\bigr)^{1/2}\sup_{|\xi|\ge N_0}\sup_{n\inℝ}|B(\xi,n)| .
```
Here $`B(\xi,n)=\int\omega(y)e(\xi\alpha(y)+(n-a\xi)y)\,dy`$, so by the argument for (2.3) and (E3) the supremum tends to 0 as $`N_0\to\infty`$, while $`b,R_0`$ do not depend on N<sub>0</sub>. This contradiction proves the first assertion of Theorem A'.

*The second assertion.* Let $`\hat G=0`$ on $`(-N,N)`$ and split F̂ at $`|\xi|=N_1:=N/(2|a|+2)`$. The part $`|\xi|\ge N_1`$ contributes o(1) by the first assertion. For $`|\xi|<N_1`$ we have $`|a\xi+\eta|\ge N/2`$, and Lemma 2.2 with ξ = 0, $`|\kappa|\le N_1`$, $`S=N/4`$, m = 2 gives
$`\sup_{|\xi|\le N_1}\int_{|n|\ge N/2}|B(\xi,n)|^2dn\to0`$; use (2.6). □

## 3. Proof of Theorem B (slope 1)

### 3.1 Construction

For $`k=1,2,\dots`$ we choose in this order: an odd prime $`p_k\ge16^k`$, an integer $`q_k\ge2^k`$, a finite union $`E^{(k+1)}`$ of disjoint compact intervals of positive length, and an integer $`r_k\ge1`$; $`E^{(1)}=[0,1]`$. Put
```math
v_k(y)=\lfloor p_k\{q_ky\}\rfloor^2\bmod p_k\in\{0,\dots,p_k-1\},\qquad\varphi_k(y)=\frac{v_k(y)}{r_kp_k}\in[0,1/r_k).
```
v<sub>k</sub> is $`1/q_k`$-periodic and constant on each interval $`[\frac j{q_kp_k},\frac{j+1}{q_kp_k})`$, j ∈ ℤ. Let $`p_i,q_i,r_i`$ (i < k) and $`E^{(k)}`$ be chosen, such that v<sub>i</sub> is constant on each component of $`E^{(k)}`$ for i < k. Choose p<sub>k</sub>, then q<sub>k</sub> with
```math
r_ip_i\mid q_k\ \ (i< k),\qquad q_k\ge2^k,\qquad\text{and so large that (3.4) below holds.}\qquad(3.1)
```
Let $`\rho_k=2^{-k-3}/(q_kp_k)`$ and let $`E^{(k+1)}`$ be $`E^{(k)}`$ minus the open intervals of radius ρ<sub>k</sub> about the points of $`\frac1{q_kp_k}ℤ`$, components of length 0 being removed. The measure removed is at most $`(q_kp_k+1)2\rho_k\le2^{-k-1}`$, and v<sub>k</sub> is constant on each component of $`E^{(k+1)}`$. Finally choose r<sub>k</sub> with
```math
q_k\mid r_k,\qquad r_k\ge2^{k+2}r_{k-1}\ (k\ge2),\qquad r_k\ge4\rho_k^{-k},\qquad r_k\ge4^kp_k^2q_k .\qquad(3.2)
```
In particular $`r_ip_i\mid q_k\mid r_k`$ for i < k, $`\sum_{i\ge k}1/r_i\le2/r_k`$, and $`\sum_{i>k}r_k/r_i\le2^{-k}`$.

Let $`E^{(\infty)}=\bigcap_kE^{(k)}`$ and let E be the set of all $`y\in E^{(\infty)}`$ with $`|E^{(\infty)}\cap(y-\delta,y+\delta)|>0`$ for all δ > 0. Then E is compact, $`|E^{(\infty)}\setminus E|=0`$, $`|E|\ge1-\sum_k2^{-k-1}=\frac12`$, $`|E^{(k)}\setminus E|\le2^{-k}`$, and E has no isolated points.
On E let $`\varphi=\sum_k\varphi_k`$; so $`0\le\varphi\le2/r_1\le1`$.

*Flatness.* For every m there is C<sub>m</sub> with $`|\varphi(y)-\varphi(y')|\le C_m|y-y'|^m`$ for $`y,y'\in E`$. Indeed let y ≠ y′ and let k be the first index for which y, y′ lie in different components of $`E^{(k+1)}`$ (it exists, since these components have length $`\le1/(q_kp_k)`$). Then $`v_i(y)=v_i(y')`$ for i < k, an interval of
length 2ρ<sub>k</sub> removed in step k lies between y and y′, and $`|\varphi(y)-\varphi(y')|\le\sum_{i\ge k}1/r_i\le2/r_k\le\rho_k^k\le|y-y'|^k`$. This proves the claim if k ≥ m; if k < m then $`|y-y'|\ge\rho_m`$ and $`|\varphi(y)-\varphi(y')|\le1`$.

*Extension.* Let $`H(t)=e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})`$, $`b(t)=e^{-1/(t(1-t))}`$ for $`0<t<1`$. These functions are real-analytic, H tends to 0, 1 and b to 0, 0 at 0, 1, and all derivatives of order ≥ 1 tend to 0 at 0 and 1. For a bounded component (u,v) of ℝ∖E, $`l=v-u`$, put
```math
\varphi(y)=\varphi(u)+(\varphi(v)-\varphi(u))H(\tfrac{y-u}l)+e^{-1/l}\,b(\tfrac{y-u}l)\qquad(u< y< v),
```
and $`\varphi(y)=\varphi(\min E)+e^{-1/(\min E-y)}`$ for $`y<\min E`$, $`\varphi(y)=\varphi(\max E)+e^{-1/(y-\max E)}`$ for $`y>\max E`$. By flatness, for every s ≥ 1 the derivative $`\varphi^{(s)}`$ is bounded on ℝ∖E by a constant K<sub>s</sub> and tends to 0 at the end points of the components.
*Claim: $`\varphi\in C^\infty(ℝ)`$ and $`\varphi^{(s)}=0`$ on E for all s ≥ 1.* Let $`\psi_0=\varphi`$ and for s ≥ 1 let $`\psi_s=\varphi^{(s)}`$ off E, $`\psi_s=0`$ on E. We show $`\psi_s'=\psi_{s+1}`$ on ℝ for s ≥ 0. Off E this is clear. Let $`y_0\in E`$ and $`y\ne y_0`$. If y ∈ E, then $`|\psi_s(y)-\psi_s(y_0)|\le C_2|y-y_0|^2`$. If
y ∉ E, let u ∈ E be the end point of the component of y between y and y<sub>0</sub>; integrating $`\psi_{s+2}`$ twice from u gives $`|\psi_s(y)-\psi_s(u)|\le K_{s+2}|y-u|^2`$, so $`|\psi_s(y)-\psi_s(y_0)|\le(K_{s+2}+C_2)|y-y_0|^2`$. Hence $`\psi_s'(y_0)=0=\psi_{s+1}(y_0)`$.

Let $`\alpha(y)=y+\varphi(y)`$. So α′ = 1 on E, and on each component of ℝ∖E the function α is real-analytic.

*Slopes.* If α′ = s on a subset of positive measure of a component of ℝ∖E, then φ′ is constant there; as φ′ → 0 at an end point, φ is constant on the component. This is false by the choice of φ (on a bounded component it would give $`\varphi(u)=\varphi(v)`$ and $`e^{-1/l}b=0`$). So
𝒜 = {1} and $`E_1=E\cap U`$ up to a null set.

*(1.3) holds.* Let $`e^{c\alpha(y)}=Ae^{cy}+B`$, $`cAB\ne0`$, on a set P, $`|P|>0`$. If $`|P\cap E|>0`$, let $`y_0\in P\cap E`$ be an accumulation point of P∩E and take difference quotients along P∩E. If $`|P\cap(u,v)|>0`$ for a component (u,v) of ℝ∖E, the relation holds on (u,v) by analyticity and on its closure
by continuity; take the one-sided derivative at an end point $`y_0\in E`$. In both cases $`c\alpha'(y_0)e^{c\alpha(y_0)}=cAe^{cy_0}`$ with $`\alpha'(y_0)=1`$, so $`e^{c\alpha(y_0)}=Ae^{cy_0}`$ and B = 0, a contradiction.

### 3.2 Proof of (\*)<sub>1</sub>

It suffices to show $`\sup_\lambda|S(\lambda,m)|\to0`$ as $`|m|\to\infty`$, m ∈ ℝ, where $`S(\lambda,m)=\int_Ee(\lambda\varphi(y)+my)\,dy`$: then the same holds with a factor e(ny), n ∈ ℤ, in the integrand, hence with a trigonometric polynomial, hence with any factor in $`L^1(E)`$, for instance τ. By conjugation let λ ≥ 0.

*One level.* Let $`p=p_k`$. For t ∈ ℝ, $`v\in\{0,\dots,p-1\}`$ we have $`e(tv)=\sum_{s\bmod p}a_s(t)e(sv/p)`$ with $`a_s(t)=\frac1p\sum_{v'<p}e((t-\frac sp)v')`$. Here $`|a_s(t)|\le\min(1,1/(2p\|t-\frac sp\|))`$, where ‖·‖ is the distance to ℤ, so $`\sum_s|a_s(t)|\le C\log p`$. Hence
```math
e(t\,v_k(y))=a_0(t)+g_{k,t}(q_ky),\qquad g_{k,t}(\theta)=\sum_{s\not\equiv0}a_s(t)\,e\bigl(s\lfloor p\{\theta\}\rfloor^2/p\bigr).
```
The n-th Fourier coefficient of the 1-periodic function $`\theta\mapsto e(s\lfloor p\{\theta\}\rfloor^2/p)`$ is $`\int_0^{1/p}e(-n\theta)d\theta\cdot\sum_{j\bmod p}e((sj^2-nj)/p)`$, of modulus $`\le p^{-1}p^{1/2}`$ for s ≢ 0 (Gauss sum). So for all real t
```math
|a_0(t)|\le1,\quad\|g_{k,t}\|_\infty\le2,\quad\sup_n|\hat g_{k,t}(n)|\le\delta_k:=Cp_k^{-1/2}\log p_k,\quad\sum_k\delta_k<\infty .\qquad(3.3)
```

*The condition on q<sub>k</sub>.* For $`t\in[0,1]^{k-1}`$ let $`W_{k,t}=1_{E^{(k)}}\prod_{i<k}e(t_iv_i)`$. This function is constant on the components of $`E^{(k)}`$. Let η<sub>h</sub> be a standard mollifier of width h. There is $`h=h_k>0`$ with $`\|W_{k,t}-W_{k,t}*\eta_h\|_1\le2^{-k}`$ for all t, and then the L<sup>1</sup> norm of
$`(W_{k,t}*\eta_h)''`$ is at most some C(k) for all t. We require
```math
\sum_{n\inℤ}\bigl|(W_{k,t}*\eta_{h_k})^\wedge(nq_k+m)\bigr|\le3\qquad\text{for all }t\in[0,1]^{k-1},\ m\inℝ .\qquad(3.4)
```
This holds for all large q<sub>k</sub>: at most two n have $`|nq_k+m|\le q_k/2`$, each of these terms is at most 1, and the others are at most $`C(k)(nq_k+m)^{-2}`$, with sum $`O(C(k)q_k^{-2})`$.

*Conclusion.* Let $`k_0\ge1`$, λ ≥ 0, and let $`k\ge k_0`$ be the least index ≥ k<sub>0</sub> with $`\lambda\le r_{k+1}/(k+1)`$. As $`\sum_{i>k}\lambda\varphi_i\le2\lambda/r_{k+1}\le2/k_0`$, replacing e(λφ) by $`\prod_{i\le k}u_i`$, $`u_i=e(\lambda\varphi_i)=e(t_iv_i)`$, $`t_i=\lambda/(r_ip_i)`$, changes $`S(\lambda,m)`$ by at most $`4\pi/k_0`$.
(u<sub>i</sub> depends only on t<sub>i</sub> mod 1.) Write $`u_i=a_i+g_i`$, $`a_i=a_0(t_i)`$, $`g_i(y)=g_{i,t_i}(q_iy)`$. By telescoping
```math
\prod_{i\le k}u_i=\prod_{i\le k_0}u_i\prod_{k_0< i\le k}a_i+\sum_{l=k_0+1}^k\Bigl(\prod_{i< l}u_i\Bigr)g_l\prod_{l< i\le k}a_i .
```
The functions $`1_E\prod_{i\le k_0}e(t_iv_i)`$, $`t\in[0,1]^{k_0}`$, form a compact set in L<sup>1</sup>, so the contribution of the first term tends to 0 as $`|m|\to\infty`$ uniformly in λ. For the l-th term, as $`|E^{(l)}\setminus E|\le2^{-l}`$,
```math
\Bigl|\int_E\prod_{i< l}u_i\ g_l\,e(my)dy\Bigr|\le2\cdot2^{-l}+2\cdot2^{-l}+\Bigl|\int(W_{l,t}*\eta_{h_l})(y)\,g_l(y)\,e(my)\,dy\Bigr| ,
```
and expanding $`g_{l,t_l}`$ in its Fourier series the last integral is $`\sum_n\hat g_{l,t_l}(n)(W_{l,t}*\eta_{h_l})^\wedge(-nq_l-m)`$, at most 3δ<sub>l</sub> by (3.3), (3.4). So
```math
\limsup_{|m|\to\infty}\sup_{\lambda\ge0}|S(\lambda,m)|\le\frac{4\pi}{k_0}+\sum_{l>k_0}(4\cdot2^{-l}+3\delta_l),
```
and $`k_0\to\infty`$ gives (\*)<sub>1</sub>.

### 3.3 Failure of (K), (D<sub>1</sub>), (D<sub>2</sub>)

By (W0) it suffices to show that $`w:=|\tau|1_E`$ has none of these properties. Let $`I_0=\int w>0`$. Let $`K_k=kp_k`$ and
```math
D_k(u)=K_k^{1/2}1[\{q_ku\}<1/K_k],\quad F_k(u)=e(r_ku)D_k(u)1_{[-2,4]}(u),\quad G_k(z)=e(-r_kz)D_k(z)1_{[-2,4]}(z).
```
$`D_k^2`$ is $`1/q_k`$-periodic with mean 1, so $`\|F_k\|^2=\|G_k\|^2=6`$. For $`x\in[0,1]`$, y ∈ E the points $`x+\alpha(y)=x+y+\varphi(y)`$ and x+y are in $`[-2,4]`$, so
```math
T_w(F_k,G_k)(x)=\int w(y)\,e(r_k\varphi(y))\,D_k(x+y+\varphi(y))\,D_k(x+y)\,dy .
```
Let $`c_k(\theta)=e(\lfloor p_k\{\theta\}\rfloor^2/p_k)`$, so $`e(v_k(y)/p_k)=c_k(q_ky)`$. We show
```math
T_w(F_k,G_k)(x)-I_0\,c_k(-q_kx)\to0\quad\text{in }L^1[0,1].\qquad(3.5)
```

(1) On E, $`e(r_k\varphi(y))=c_k(q_ky)+O(2^{-k})`$, because $`r_k\varphi_i=v_ir_k/(r_ip_i)\inℤ`$ for i < k, $`r_k\varphi_k=v_k/p_k`$, and $`\sum_{i>k}r_k\varphi_i\le2^{-k}`$.

(2) On E, $`q_k\varphi(y)\inℤ+[0,2q_k/r_k]`$, because $`r_ip_i\mid q_k`$ for i < k. So $`D_k(z+\varphi(y))=D_k(z+s)`$ with some $`0\le s\le2/r_k`$. The function $`\sup_{0\le s\le2/r_k}|D_k(z+s)-D_k(z)|`$ on $`[-1,3]`$ is at most $`K_k^{1/2}`$ and vanishes outside a set of measure $`O(q_k/r_k)`$. So its $`L^2[-1,3]`$ norm is
$`O((K_kq_k/r_k)^{1/2})=o(1)`$ by (3.2). By Cauchy–Schwarz (in $`z=x+y`$, for fixed y), replacing $`D_k(x+y+\varphi(y))`$ by $`D_k(x+y)`$ changes $`T_w(F_k,G_k)`$ by o(1) in $`L^1[0,1]`$. With (1) and $`\int_0^1\int w(y)D_k(x+y)^2dy\,dx=O(1)`$ we get in $`L^1[0,1]`$
```math
T_w(F_k,G_k)(x)=\int w(y)c_k(q_ky)D_k(x+y)^2dy+o(1).
```

(3) If $`D_k(x+y)\ne0`$ then $`q_ky\equiv-q_kx+\theta`$ mod 1 with $`0\le\theta<1/K_k`$, and then $`c_k(q_ky)=c_k(-q_kx)`$ unless $`\{-p_kq_kx\}\ge1-p_k/K_k=1-\frac1k`$. The set $`X_k\subset[0,1]`$ of these exceptional x has measure $`\frac1k`$. So with $`N_k(x)=\int w(y)D_k(x+y)^2dy`$ the last integral is $`c_k(-q_kx)N_k(x)+O(1_{X_k}(x)N_k(x))`$.

(4) $`N_k\to I_0`$ in $`L^2[0,1]`$: let $`D_k(u)^2=\sum_nd_ne(nq_ku)`$, $`|d_n|\le d_0=1`$. N<sub>k</sub> is 1-periodic with Fourier series $`\sum_nd_n\hat w(-nq_k)e(nq_kx)`$, and $`\hat w(0)=I_0`$, so $`\|N_k-I_0\|_{L^2[0,1]}^2\le\sum_{|m|\ge q_k}|\hat w(m)|^2\to0`$, as $`w\in L^2[0,1]`$. In particular $`\int_{X_k}N_k\to0`$.
This proves (3.5).

The function $`x\mapsto c_k(-q_kx)`$ has modulus 1 and its Fourier coefficients on [0,1] are 0 or Fourier coefficients of c<sub>k</sub>, hence at most $`p_k^{-1/2}`$ in modulus (Gauss sums). If w had (K), a subsequence of $`T_w(F_k,G_k)`$ would converge in $`L^2[0,1]`$, so by (3.5) a subsequence of $`c_k(-q_kx)`$ would converge in
$`L^1[0,1]`$; the limit would have all Fourier coefficients 0 and modulus 1 a.e., which is impossible.

(D<sub>1</sub>) and (D<sub>2</sub>) fail as well: $`D_k1_{[-2,4]}`$ has $`O(q_k)`$ jumps of height $`K_k^{1/2}`$, so $`\|D_k1_{[-2,4]}(\cdot+s)-D_k1_{[-2,4]}\|^2=O(K_kq_k|s|)`$ and $`\int_{|\xi|\ge r_k/2}|(D_k1_{[-2,4]})^\wedge|^2d\xi=O(K_kq_k/r_k)\to0`$. So the part of $`\hat F_k`$ on $`(-r_k/2,r_k/2)`$ tends to 0 in L<sup>2</sup>, while
$`\|T_w(F_k,G_k)\|_{L^1[0,1]}\to I_0>0`$ by (3.5). □

**Remark (what fails).** For this α, $`\int_Ee(q_k\varphi(y))\,dy\to|E|`$ although $`q_k\to\infty`$; so $`(**)_1`$ is false. (\*)<sub>1</sub> cannot see this, because it only concerns $`|m|\to\infty`$. Inputs of high frequency see φ as if it had values in $`\frac1{q_k}ℤ`$, and combs D<sub>k</sub> exploit this.

## 4. What this does and does not settle

**Settled.**

1. *The question of P063, "do (1.3) and (\*)<sub>a</sub> for all a ∈ 𝒜 imply (K)?"*: yes if $`|E_0|=|E_1|=0`$ (Corollary 1.3, for every C<sup>∞</sup> map, with no assumption on the structure of the sets E<sub>a</sub>); no in general (Theorem B, a C<sup>∞</sup> map with 𝒜 = {1}).
2. *Slopes* $`a\ne0,1`$: the non-explicit window test of Wang's Theorem 1.2 can be replaced by (\*)<sub>a</sub>, equivalently by $`(**)_a`$: smallness of all single Fourier coefficients of $`\tau1_{E_a}e(\lambda\alpha)`$ as $`|\lambda|\to\infty`$. The result is qualitative; no rate is claimed.
3. *Slope 1*: (\*)<sub>1</sub> is necessary for (K) and not sufficient. $`(**)_1`$ is necessary for (D<sub>1</sub>), (D<sub>2</sub>) and is strictly stronger than (\*)<sub>1</sub>. $`(**)_1`$ is not necessary for (K): if $`\alpha(y)=y+b`$ on E<sub>1</sub>, then $`T_{\tau1_{E_1}}(f,g)`$ is the convolution of the L<sup>1</sup> function
$`f(\cdot+b)g`$ with a fixed bounded function of compact support, and (K) holds for this weight.

**Not settled.**

4. *Slope 0*: (\*)<sub>0</sub> is necessary for (K) and (D<sub>r</sub>) (Lemma 1.2). Whether it is sufficient for $`\tau1_{E_0}`$ is open. *(Added on 31 December 2026: it is sufficient, see `NOTE-SLOPE-0.md`, Theorem C; so the implication that is missing in item 6 is proved, too.)*
5. *Slope 1*: whether $`(**)_1`$ implies (D<sub>2</sub>) for $`\tau1_{E_1}`$. This is the same question as 4: put $`z=x+y`$ in $`\iint\omega(y)f(x+y+\varphi(y))g(x+y)h(x)\,dx\,dy`$ to get $`\iint\omega(y)f(z+\varphi(y))h(z-y)g(z)\,dz\,dy`$, which after y → −y is the trilinear form for the map
$`y\mapsto\varphi(-y)`$ (slope 0 on −E<sub>1</sub>). An explicit condition equivalent to (K) for $`\tau1_{E_1}`$ is not known either. *(Added on 30 December 2026: a necessary and sufficient condition is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A.)*
6. By Corollary 1.4 nothing else remains for the qualitative question for smooth maps, given (W1)–(W3). The natural conjecture is: (D<sub>1</sub>) ⇔ (D<sub>2</sub>) ⇔ (1.3) and $`(**)_a`$ for every a ∈ 𝒜. By Lemma 1.2 and Theorem A only the implication "$`(**)_0\Rightarrow`$ (D<sub>2</sub>) for $`\tau1_{E_0}`$" is missing.

**Why the proof of Theorem A stops at a = 0.** Proposition 2.3 holds for a = 0. Two other steps fail. (i) In Proposition 2.6 the dual function V<sub>i</sub> is bounded only if a ≠ 0. (ii) Lemma 2.7 is false for a = 0: if a = 0 the frequency ap+q does not see p, and near-extremizers of the discrete inequality can have many atoms.

**What is new, what is due to others.** The question is Bourgain's (IHES/M/87/03). The conditions (1.3), (\*\*)-type frequency tests, the reduction to the sets E<sub>a</sub> and the facts (W0)–(W3) are due to Wang (2612.09441v1). To our knowledge, the first example with a slope set of positive measure, $`a\notin\{0,1\}`$, for which (K) holds, and the first one for which (K) fails although every fixed linear projection is Rajchman, are also his (Theorem 1.3); a map with α = 3y on a fat Cantor set, for which (K) fails, was known before (sheet P063 of this collection). The condition (\*)<sub>a</sub> and the question whether it suffices come from the
P063 sheet of this project. New here, to our knowledge: Theorem A and Corollaries 1.3, 1.4, Theorem B, and the lemmas used for them. The tools are standard: Cauchy–Schwarz/box-norm arguments as in the inverse theorems for bilinear averages, ultraproducts, Gauss sums.
