# BLIND1 — Blind reconstruction: averages over bounded orthonormal $\psi_2$ systems (Bourgain–Lewko, Problem 10.3)

Project BOURGAIN72 (owner: Paata Ivanisvili). Role: blind reconstructor no. 1.

Protocol. The section "Independent reconstruction" was written and saved **before** any file under
`targets/` or `catalog/` was opened, and without any web search on this claim. Inputs used: the source paper
(J. Bourgain, M. Lewko, *Sidonicity and variants of Kaczmarz's problem*, arXiv:1504.05290v3: Theorem
`thm:RadMajor`, Problem `pro:Ave` = Problem 10.3) and standard facts (Prékopa–Leindler, the Khatri–Šidák slab
inequality, Jensen, Chebyshev's association inequality). Numerical constants were checked with a short script
(standard normal tables; a Monte Carlo run of the construction for block sizes $m=8,64,256$ agreed with all claims).

---

## Independent reconstruction

### 0. Verdict and statement

**Verdict: the claim is TRUE.** Problem 10.3 has a negative answer, with a $\sqrt{\log n}$ gap and explicit
absolute constants.

*Conventions.* $r_1,r_2,\dots$ are independent Rademacher variables; $g$ is a standard normal variable;
$\gamma_d$ is the standard Gaussian measure on $\mathbb R^d$; $\bar\Phi(t)=\mathbb P(g>t)$;
$\varphi_N(t)=(2\pi)^{-1/2}e^{-t^2/2}$. For a scalar vector $a$, $|a|=(\sum_j|a_j|^2)^{1/2}$.
$\|f\|_{\psi_2}=\inf\{s>0:\ \mathbb E\,e^{|f|^2/s^2}\le 2\}$ (the Orlicz norm of $e^{x^2}-1$, as in the paper).
$\log$ is the natural logarithm. For nonnegative random variables, $V\preceq W$ (stochastic domination) means
$\mathbb P(V>t)\le\mathbb P(W>t)$ for all $t\ge 0$.

**Theorem R.** Put $M_0=13/4$, $C_0=9/4$, $c=1/7$. For every integer $n\ge 1$ there exist a probability space
$(\Omega,\mu)$, real-valued functions $\phi_1,\dots,\phi_n$ on $\Omega$, the normed space $X=\ell_\infty^d$ with
$d\le n$, and vectors $x_1,\dots,x_n\in X$ such that

1. (orthonormal) $\int\phi_j\phi_k\,d\mu=\delta_{jk}$;
2. (uniformly bounded) $|\phi_j(\omega)|\le M_0$ for all $\omega\in\Omega$ and all $j$;
3. ($\psi_2$) $\|\sum_j a_j\phi_j\|_{\psi_2}\le C_0|a|$ for all $a\in\mathbb C^n$ (and $\le 1.77\,|a|$ for $a\in\mathbb R^n$);
4. (small $\phi$-sums, pointwise) $\|\sum_j\phi_j(\omega)x_j\|_X\le M_0$ for **every** $\omega\in\Omega$;
5. (large Rademacher sums) $\mathbb E\|\sum_j r_jx_j\|_X\ge(1-e^{-1})\sqrt{\tfrac12\log_2 n}\ \ge 0.53\sqrt{\log n}$.

Consequently
$$\mathbb E\Big\|\sum_{j=1}^n r_jx_j\Big\|\ \ge\ c\,\sqrt{\log n}\int\Big\|\sum_{j=1}^n\phi_jx_j\Big\|\,d\mu\qquad(\text{in fact with }c=0.165),$$
so there is no constant $K=K(C,M)$, independent of $n$, $X$, $(x_j)$, reversing inequality (`eq:radMaj`).
(For $n=1$ the inequality is vacuous since $\log 1=0$.)

### 1. Three auxiliary lemmas

**Lemma 1 (Khatri–Šidák slab inequality).** Let $K\subset\mathbb R^d$ be closed, convex and symmetric ($K=-K$),
let $w\in\mathbb R^d\setminus\{0\}$, $t\ge0$ and $S=\{z:\ |\langle w,z\rangle|\le t\}$. Then
$$\gamma_d(K\cap S)\ \ge\ \gamma_d(K)\,\gamma_d(S).$$
Consequently:
(i) for symmetric slabs $S_1,\dots,S_k$ (each of the above form), $\gamma_d(S_1\cap\dots\cap S_k)\ge\prod_i\gamma_d(S_i)$;
(ii) if $\gamma_d(K)>0$ and $Z\sim\gamma_d(\,\cdot\mid K)$, then $|\langle w,Z\rangle|\preceq|w|\,|g|$ for every $w\in\mathbb R^d$.

(This is classical: C. G. Khatri, Ann. Math. Statist. 38 (1967); Z. Šidák, J. Amer. Statist. Assoc. 62 (1967);
it is also the slab case of Royen's Gaussian correlation inequality. A self-contained proof follows.)

*Proof.* We may assume $|w|=1$. Write $z=sw+v$ with $v\perp w$; under $\gamma_d$, $s=\langle w,z\rangle\sim N(0,1)$
and $v\sim\gamma_{w^\perp}$ are independent. Let $K_s=\{v\in w^\perp:\ sw+v\in K\}$ and $F(s)=\gamma_{w^\perp}(K_s)$.
Then $\gamma_d(K\cap S)=\mathbb E[\mathbf 1_{\{|g|\le t\}}F(g)]$ and $\gamma_d(K)=\mathbb E F(g)$.

* $F$ is even: $K_{-s}=-K_s$ because $K=-K$, and $\gamma_{w^\perp}$ is symmetric.
* $F$ is nonincreasing on $[0,\infty)$: for $0\le s<s'$ write $s=\lambda s'+(1-\lambda)(-s')$ with
  $\lambda=\frac{s'+s}{2s'}\in[\tfrac12,1)$. Convexity of $K$ gives $K_s\supseteq\lambda K_{s'}+(1-\lambda)K_{-s'}$,
  and log-concavity of Gaussian measure (Prékopa–Leindler) gives
  $F(s)\ge F(s')^{\lambda}F(-s')^{1-\lambda}=F(s')$ (trivial if $K_{s'}=\emptyset$).

Thus $u\mapsto\mathbf 1_{\{u\le t\}}$ and $u\mapsto F(u)$ are both nonincreasing functions of $u=|g|$, and by
Chebyshev's association inequality ($\mathbb E[(f(U)-f(U'))(h(U)-h(U'))]\ge 0$ for i.i.d. $U,U'$ and $f,h$ both
nonincreasing) $\mathbb E[\mathbf 1_{\{|g|\le t\}}F(|g|)]\ge\mathbb P(|g|\le t)\,\mathbb E F(|g|)$, which is the claim.
(i) follows by induction, applying the inequality with $K=S_2\cap\dots\cap S_k$ and $S=S_1$.
(ii) For $w\neq0$: $\mathbb P(|\langle w,Z\rangle|\le t)=\gamma_d(K\cap S)/\gamma_d(K)\ge\gamma_d(S)=\mathbb P(|w||g|\le t)$;
$w=0$ is trivial. $\square$

**Lemma 2 (second moment after conditioning).** Let $K\subset\mathbb R^d$ be Borel with $\gamma_d(K)\ge e^{-\varepsilon d}$,
and $Z\sim\gamma_d(\,\cdot\mid K)$. Then for every $\lambda>0$,
$$\mathbb E|Z|^2\ \ge\ \frac d\lambda\Big(\tfrac12\log(1+2\lambda)-\varepsilon\Big).$$

*Proof.* With $G\sim\gamma_d$, Jensen's inequality and $\mathbf 1_K\le1$ give
$-\lambda\,\mathbb E|Z|^2\le\log\mathbb E e^{-\lambda|Z|^2}=\log\frac{\mathbb E[e^{-\lambda|G|^2}\mathbf 1_K(G)]}{\gamma_d(K)}
\le\log\frac{(1+2\lambda)^{-d/2}}{\gamma_d(K)}\le-\tfrac d2\log(1+2\lambda)+\varepsilon d.$ $\square$

**Lemma 3 ($\psi_2$ from Gaussian domination).** Let $Y$ be a random vector in $\mathbb R^n$ with
$|\langle w,Y\rangle|\preceq\kappa|w|\,|g|$ for every $w\in\mathbb R^n$. Then $\|\langle a,Y\rangle\|_{\psi_2}\le\sqrt{8/3}\,\kappa|a|$
for $a\in\mathbb R^n$, and $\|\sum_ja_jY_j\|_{\psi_2}\le\sqrt{64/15}\,\kappa|a|$ for $a\in\mathbb C^n$.

*Proof.* Domination gives $\mathbb E F(|\langle w,Y\rangle|)\le\mathbb E F(\kappa|w||g|)$ for every nondecreasing $F\ge0$.
Real $a$: $\mathbb E e^{\langle a,Y\rangle^2/s^2}\le\mathbb E e^{\kappa^2|a|^2g^2/s^2}=(1-2\kappa^2|a|^2/s^2)^{-1/2}$, which equals
$2$ at $s^2=\frac83\kappa^2|a|^2$. Complex $a=u+iv$ ($u,v\in\mathbb R^n$): $|\sum_ja_jY_j|^2=\langle u,Y\rangle^2+\langle v,Y\rangle^2$, so by
Cauchy–Schwarz
$\mathbb E e^{|\sum a_jY_j|^2/s^2}\le(\mathbb E e^{2\langle u,Y\rangle^2/s^2})^{1/2}(\mathbb E e^{2\langle v,Y\rangle^2/s^2})^{1/2}
\le[(1-\alpha)(1-\beta)]^{-1/4}\le(1-\alpha-\beta)^{-1/4}$ with $\alpha=4\kappa^2|u|^2/s^2$, $\beta=4\kappa^2|v|^2/s^2$.
At $s^2=\frac{64}{15}\kappa^2|a|^2$ we get $\alpha+\beta=\frac{15}{16}$ and the bound equals $2$. $\square$

### 2. The construction ($n\ge2$)

*Hadamard block.* For $p\ge1$ let $m=2^p$, $Q=\mathbb F_2^p$ (so $|Q|=m$), $h_y(x)=(-1)^{x\cdot y}$ for $x,y\in Q$, and
for $z\in\mathbb R^Q$ put $\hat z(y)=m^{-1/2}\sum_{x\in Q}(-1)^{x\cdot y}z(x)$. The map $z\mapsto\hat z$ is orthogonal
(the $h_y$ are pairwise orthogonal characters of Euclidean norm $\sqrt m$). Let
$$K_m=\{z\in\mathbb R^Q:\ |z(x)|\le 3\ \ \forall x\in Q,\ \ |\hat z(y)|\le 3\ \ \forall y\in Q\},$$
an intersection of $2m$ symmetric slabs whose normals $e_x$ and $m^{-1/2}h_y$ are unit vectors.

*Parameters.* Given $n\ge2$, let $p\ge1$ be the largest integer with $2^{2^p-1}\le n$ (it exists since
$2^{2^1-1}=2\le n$), and put $m=2^p$, $N=\lfloor n/m\rfloor$, $n_0=mN$, $P=n-n_0\in\{0,\dots,m-1\}$. Then

* (2.1) $N\ge 2^{m-1}/m$, because $2^{m-1}/m=2^{m-1-p}$ is an integer $\le n/m$; hence $2mN\ge 2^m$;
* (2.2) $n<2^{2m-1}$ by maximality of $p$; hence $m>\tfrac12\log_2 n$.

*Probability space.* Index set $I=([N]\times Q)\sqcup[P]$, so $|I|=n$. Let
$$K=K_m^{\,N}\times[-3,3]^{P}\subset\mathbb R^{I},\qquad \Omega=\mathbb R^{I},\qquad \mu=\gamma_n(\,\cdot\mid K)$$
($\gamma_n(K)>0$ since $K$ contains a neighbourhood of $0$). Let $Z=(Z_i)_{i\in I}$ be the coordinate functions,
$\sigma^2=\int Z_{(1,0)}^2\,d\mu$, $\tau^2=\mathbb E[g^2\mid |g|\le 3]$, and
$$\phi_{(b,x)}=Z_{(b,x)}/\sigma\quad((b,x)\in[N]\times Q),\qquad \phi_i=Z_i/\tau\quad(i\in[P]).$$

*Space and vectors.* $X=\ell_\infty([N]\times Q)=\ell_\infty^{n_0}$ with unit vectors $e_{(b,y)}$;
$$x_{(b,x)}=m^{-1/2}\sum_{y\in Q}(-1)^{x\cdot y}e_{(b,y)},\qquad x_i=0\ \ (i\in[P]).$$
For scalars $(c_j)_{j\in I}$, writing $c^{(b)}=(c_{(b,x)})_{x\in Q}$,
$$\Big\|\sum_j c_jx_j\Big\|_X=\max_{b\in[N]}\ \max_{y\in Q}\ \big|\widehat{c^{(b)}}(y)\big|. \tag{2.3}$$

### 3. Structure of $\mu$

* (3.1) *Product structure.* $K$ is a product set and $\gamma_n$ a product measure, so
  $\mu=\mu_m^{\otimes N}\otimes\nu^{\otimes P}$ with $\mu_m=\gamma_m(\,\cdot\mid K_m)$ and $\nu=\gamma_1(\,\cdot\mid[-3,3])$.
* (3.2) *Symmetries of $K_m$.* For $s\in Q$ let $(D_sz)(x)=(-1)^{s\cdot x}z(x)$ (modulation) and $(T_sz)(x)=z(x+s)$
  (translation). Both are signed permutation matrices, hence preserve $\gamma_m$, and
  $\widehat{D_sz}(y)=\hat z(y+s)$, $\widehat{T_sz}(y)=(-1)^{s\cdot y}\hat z(y)$. So both permute the $2m$ constraints
  of $K_m$ up to sign: $D_sK_m=T_sK_m=K_m$, and also $-K_m=K_m$. Hence $\mu_m$ is invariant under $D_s$, $T_s$, $-\mathrm{Id}$.

### 4. Orthonormality

By (3.1) and the symmetry $-\mathrm{Id}$, all coordinates are centred, and coordinates in different factors are
independent, hence uncorrelated. Inside one block let $x\ne x'$ and choose $s\in Q$ with $s\cdot(x+x')=1$
(possible because $x+x'\neq0$). Invariance under $D_s$ gives
$\mathbb E\,Z(x)Z(x')=(-1)^{s\cdot x+s\cdot x'}\,\mathbb E\,Z(x)Z(x')=-\mathbb E\,Z(x)Z(x')$, so it vanishes.
Invariance under $T_s$ gives $\mathbb E Z(x)^2=\mathbb E Z(x+s)^2$, so all coordinates of a block have the same variance,
which is $\sigma^2$ in every block by (3.1). Padding coordinates have variance $\tau^2$. Hence
$\int\phi_j\phi_k\,d\mu=\delta_{jk}$.

### 5. Variance bounds

By Lemma 1(i), $\gamma_m(K_m)\ge(1-q)^{2m}=e^{-\varepsilon m}$ with $q=2\bar\Phi(3)=0.0026998$ and
$\varepsilon=-2\log(1-q)=0.0054069$. Lemma 2 with $d=m$ and $\lambda=1/12$ gives
$\mathbb E_{\mu_m}|Z|^2\ge m\,(6\log\tfrac76-12\varepsilon)=0.86002\,m$. By §4, $\sigma^2=\mathbb E_{\mu_m}|Z|^2/m\ge0.86$
(for every block size $m$). Also $\tau^2=1-\frac{6\varphi_N(3)}{1-q}=0.97334$. Hence
$$\sigma_*:=\min(\sigma,\tau)\ \ge\ \sqrt{0.86}\ >\ 0.9273 .$$
(Monte Carlo gives $\sigma^2\approx0.95$; the bound $0.86$ is all that is used.)

### 6. Uniform boundedness and the $\psi_2$ condition

On $K=\operatorname{supp}\mu$ we have $|Z_i|\le3$, so $|\phi_j|\le 3/\sigma_*<3.235<13/4=M_0$.

$\phi=DZ$ with $D$ diagonal with entries $1/\sigma$ or $1/\tau$, so $|Dw|\le|w|/\sigma_*$. The set $K\subset\mathbb R^n$ is
closed, convex and symmetric (an intersection of symmetric slabs), so Lemma 1(ii) in $\mathbb R^n$ gives, for every
$w\in\mathbb R^n$,
$$|\langle w,\phi\rangle|=|\langle Dw,Z\rangle|\ \preceq\ |Dw|\,|g|\ \preceq\ (|w|/\sigma_*)\,|g| .$$
Lemma 3 with $\kappa=1/\sigma_*$ yields $\psi_2$ constants $\le\sqrt{8/3}/\sigma_*<1.761$ for real coefficients and
$\le\sqrt{64/15}/\sigma_*<2.228<9/4=C_0$ for complex coefficients.

### 7. The two averages

* (7.1) *$\phi$-average.* For $z\in K$, by (2.3) with $c_j=\phi_j(z)$ (padding terms vanish since $x_i=0$):
  $\|\sum_j\phi_j(z)x_j\|_X=\sigma^{-1}\max_b\|\widehat{z^{(b)}}\|_\infty\le 3/\sigma<13/4$. Hence
  $\int\|\sum_j\phi_jx_j\|\,d\mu\le 3/\sigma$. This is item 4.
* (7.2) *Rademacher average.* Let $E_b=\{r^{(b)}\in\{\pm h_y:\ y\in Q\}\}$, where $r^{(b)}=(r_{(b,x)})_{x\in Q}$. The $2m$
  sign vectors $\pm h_y$ are distinct (the $h_y$ are orthogonal and $h_y(0)=1$), so $\mathbb P(E_b)=2m\,2^{-m}$, and the
  events $E_b$, $b\in[N]$, are independent. On $E_b$, say $r^{(b)}=\theta h_{y_0}$ with $\theta=\pm1$, we have
  $|\widehat{r^{(b)}}(y_0)|=m^{-1/2}\cdot m=\sqrt m$. By (2.3) and (2.1),
  $$\mathbb E\Big\|\sum_j r_jx_j\Big\|\ \ge\ \sqrt m\ \mathbb P\Big(\bigcup_b E_b\Big)=\sqrt m\big(1-(1-2m2^{-m})^N\big)\ \ge\ \sqrt m\,\big(1-e^{-2mN/2^m}\big)\ \ge\ (1-e^{-1})\sqrt m .$$
* (7.3) *Conclusion.* By (2.2), $\sqrt m>\sqrt{\tfrac12\log_2 n}=0.84932\sqrt{\log n}$; so item 5 holds with
  $(1-e^{-1})\cdot0.84932=0.5368$, and
  $$\frac{\mathbb E\|\sum_j r_jx_j\|}{\int\|\sum_j\phi_jx_j\|\,d\mu}\ \ge\ \frac{(1-e^{-1})\,\sigma\sqrt m}{3}\ \ge\ 0.1954\sqrt m\ >\ 0.1659\sqrt{\log n}\ >\ \tfrac17\sqrt{\log n}.$$

Items 1–3 were proved in §§4–6, so Theorem R holds for every $n\ge2$. For $n=1$ take $\phi_1=Z/\tau$ on
$([-3,3],\nu)$, $X=\mathbb R$, $x_1=0$ (all items hold trivially). $\square$

### 8. Remarks

1. *Mechanism.* With $N\approx2^m/(2m)$ independent blocks, Rademacher signs coincide with $\pm$ a Hadamard row in
   some block with probability $\ge1-e^{-1}$, producing a Walsh coefficient of size $\sqrt m\asymp\sqrt{\log n}$. The
   $\phi$-system is a Gaussian vector forced to have both its coordinates and its blockwise Walsh transform
   bounded by $3$. The Khatri–Šidák inequality shows that this conditioning cannot destroy subgaussianity, Jensen
   shows it costs at most $14\%$ of the variance, and the translation/modulation group of $\mathbb F_2^p$ (which
   permutes the constraints) forces the covariance to be scalar. Equivalently: $\phi$ and its blockwise Walsh
   transform $U\phi$ are *both* uniformly bounded orthonormal $\psi_2$ systems, while for Rademacher signs $Ur$ is
   not bounded.
2. *The $\phi$-average is of order one, i.e. as small as possible.* For any orthonormal $\psi_2(C_0)$ system and
   $f=\sum a_j\phi_j$, $\mathbb E f^4\le 2C_0^4|a|^4$ and Hölder give $\mathbb E|f|\ge|a|/(\sqrt2C_0^2)$; testing (2.3) against the
   coordinate functional $e^*_{(b,y)}$ (for which $|a|=1$) shows $\int\|\sum\phi_jx_j\|\ge 1/(\sqrt2C_0^2)$.
3. *Gaussian averages.* Here $\sum_j g_jx_j$ has i.i.d. $N(0,1)$ coordinates, so $\mathbb E\|\sum g_jx_j\|\asymp\sqrt{\log n}$:
   the example also shows that $\phi$-averages of a bounded orthonormal $\psi_2$ system can be smaller than Gaussian
   averages by a factor $\sqrt{\log n}$ (the upper bound $\int\|\sum\phi_jx_j\|\lesssim C\,\mathbb E\|\sum g_jx_j\|$ is the
   majorizing-measure/Preston direction used in the paper).
4. *A single infinite system.* Take the systems of Theorem R for $n_k=2^{2^k-1}$ ($p=k$, no padding) on independent
   factors $(\Omega_k,\mu_k)$ and form the product space. The union is an infinite orthonormal system, uniformly
   bounded by $13/4$. Every finite linear combination lives on finitely many factors, where $\bigotimes\mu_k$ is again a
   standard Gaussian conditioned on an intersection of symmetric slabs, so §6 applies verbatim: the union is
   $\psi_2(9/4)$. Its finite subsystems have ratios $\ge\frac17\sqrt{\log n_k}\to\infty$.
5. *Variants.* Any thresholds $A,B>0$ in place of $3,3$ work, since Lemma 2 gives $\sigma^2>0$ for every finite $\varepsilon$;
   only the constants change. One can also use a single full Hadamard block ($m=n=2^k$) and Talagrand's Sudakov
   minoration for Bernoulli processes to get $\mathbb E\|Ur\|_\infty\gtrsim\sqrt{\log n}$, at the cost of a non-explicit $c$;
   the block version above keeps everything elementary and explicit.
6. *Not addressed.* Whether $\sqrt{\log n}$ is the largest possible gap, i.e. whether
   $\mathbb E\|\sum r_jx_j\|\le K(C,M)\sqrt{\log n}\int\|\sum\phi_jx_j\|$ always holds, is not claimed here.

---

## Comparison and rating

Written only after the section above was saved. `targets/sidon-ave/CONSTRUCTOR.md` (Secs. 0–9) was then read in
full. Its code directory was not opened.

### Ratings

| item | rating | basis |
|---|---|---|
| **The claim** (absolute $C_0,M_0,c$; for every $n$ a bounded orthonormal $\psi_2(C_0)$ system, $X$, $x_j$ with $\mathbb E\Vert\sum r_jx_j\Vert\ge c\sqrt{\log n}\int\Vert\sum\phi_jx_j\Vert$) | **VALID** | Reproved here independently by a different construction (Theorem R: $M_0=13/4$, $C_0=9/4$, $c=1/7$, in fact $0.166$). The constructor's proof (Thm A + Cor A') is also correct. |
| **Theorem A** (stopped walks $\Phi_{L,m}$, $m\ge2^L$: orthonormal, bounded by $\sqrt2$, $\psi_2$ $4/\sqrt3$ real and $\sqrt{128/15}$ complex, ratio $\ge0.167714\sqrt L$ in $\ell_\infty^m$) | **VALID** | Checked line by line, see below. |
| **Corollary A'** (all $n\ge2$: $K_n(2.93,\sqrt2)\ge\max(1,0.0838\sqrt{\log_2n})\ge0.1007\sqrt{\ln n}$) | **VALID** | Parameter choice, padding and arithmetic checked. |
| **Prop A** (copies with block signs stay in the class; $K(\Phi^{(m)})\ge(1-(1-2^{-L})^m)\kappa_{\mathbb R}(\Phi)$, complex version with $2/\pi$) | **VALID** | (a), (b), (c) and Lemma P checked. |
| **Cor A1** (a uniform reverse inequality would make every bounded $\psi_2$ orthonormal system Sidon, which BL `thm:CE` contradicts, so the literal Problem 10.3 has a negative answer) | **VALID** (qualitative; uses BL `thm:CE`) | The deduction is correct. I re-checked `thm:CE` in the source TeX (orthonormality under $\Psi\,d\mu$, the bound $7$, $\psi_2$ via Hausdorff–Young and `lem:knpIn`, real bad coefficients $a_0=-1/\sqrt{\log n}$, $a_i=1/n$) and found it sound. |

No mathematical error was found in Theorem A, Corollary A', Prop A, Lemma P or Cor A1.

### Verification notes on the constructor's rated statements

* *A1(a)–(c).* Freezing after the first exit gives (a). (b): $\{v_k=0\}\subset\{\max_{j\le k-1}|W_j|>T\}$ (unstopped
  walk). Maximal Azuma gives $2e^{-T^2/(2(k-1))}\le2e^{-\theta^2/2}=\tfrac12$, using $k-1<L$ and $\theta^2=2\ln4$.
  (c): integer $\pm1$ steps and freezing give $|S_k|\le\lfloor T\rfloor+1$ for every $\omega$.
* *A2.* $f_{R,k}=\omega_{R,k}v_{R,k}$ is a martingale difference sequence within a block. Blocks are independent and
  centred, $\mathbb Ef^2=p_k^2$, and $|\varphi|\le1/p_k\le\sqrt2$. Correct.
* *A3.* Along the lexicographic filtration, $v_{R,k}$ is predictable. The bound
  $\cosh(\lambda av/p_k)\le e^{\lambda^2a^2v/(2p_k^2)}\le e^{\lambda^2a^2}$ gives the MGF proxy $2|a|^2$. The Gaussian trick
  then gives $\sqrt{8/3}\cdot\sqrt2=4/\sqrt3$ (real) and $\sqrt{64/15}\cdot\sqrt2=\sqrt{128/15}$ (complex). The complex
  step ($(1-4s\sigma_U^2)^{-1/4}(1-4s\sigma_V^2)^{-1/4}\le(1-4s\sigma^2)^{-1/4}$) is the same inequality as my Lemma 3.
* *A4/A5.* With $x_{R,k}=p_ke_R$, the $\varphi$-side equals $\max_R|S^R_L|\le\lfloor\theta\sqrt L\rfloor+1$ pointwise. The
  all-plus event in some block has probability $1-(1-2^{-L})^m\ge1-e^{-1}$, and $\sum p_k\ge L/\sqrt2$. Also
  $c_A=(1-e^{-1})/(\sqrt2(\theta+1))=0.167714$, and the asymptotic constant $0.268437$, are both correct.
* *Cor A'.* $L=\lfloor\tfrac12\log_2n\rfloor$, $m=\lfloor n/L\rfloor\ge2n/\log_2n-1\ge\sqrt n\ge2^L$ for $n\ge16$.
  Independent-sign padding keeps the MGF proxy. Also $\sqrt L\ge\sqrt{\tfrac14\log_2n}$, $c_A/2=0.08386$,
  $\times1.2011=0.1007$, and the cases $n<16$ are trivial since $K\ge1$. Correct.
* *Prop A / Lemma P.* $\mathbb EY^{2k}\le k!s^{2k}$ and $\binom{2k}{k}\ge2^k$ give $\mathbb Ee^{\lambda Y}\le e^{\lambda^2s^2/2}$ for symmetric
  $Y$. The block signs $\rho_R$ give orthogonality across copies without assuming mean zero. The test
  $x_{R,k}=a_ke_R$ in $\ell_\infty^m$ is correct, as is the $2/\pi$ sign-vector argument in the complex case.
* *Cor A1.* With $C=C'/2.066$, the copies have complex $\psi_2$ constant $\le2.0656\,C\le C'$. Then let $m\to\infty$ and
  pass to finite subsystems. Correct.

### Discrepancies between this reconstruction and CONSTRUCTOR.md

None of these affect validity.

1. **Different block systems.** The constructor uses Maurey's stopped random walk on the uniform cube, a martingale
   difference system. I use a standard Gaussian conditioned on the symmetric polytope "all coordinates and all
   blockwise Walsh coefficients $\le3$", a continuous log-concave system.
2. **Different tools.** Constructor: conditional-cosh MGF bounds, maximal Azuma, and orthogonality through
   martingale differences. Mine: the Khatri–Šidák slab inequality (via Prékopa–Leindler) for $\psi_2$, Jensen for the
   variance, and the translation/modulation group of $\mathbb F_2^p$ for orthogonality.
3. **Different rare event and test space.** Constructor: the all-plus pattern in one of $m\ge2^L$ blocks of length
   $L$, tested in $\ell_\infty^m$ with one coordinate per block ($m\approx n/\log n$). Mine: a $\pm$Hadamard row in one of
   $N\approx2^m/m$ blocks of size $m$, tested in $\ell_\infty^{n_0}$ with $m$ Walsh coordinates per block ($n_0\approx n$).
   Using all $m$ rows lowers the number of blocks needed by a factor $m$, which changes only constants.
4. **Constants.**

   | | $M_0$ | $C_0$ (complex) | $C_0$ (real) | $c$ (natural log, all $n\ge2$) |
   |---|---|---|---|---|
   | constructor | $\sqrt2$ | $2.9212$ | $2.3094$ | $0.1007$ |
   | this reconstruction | $3.235$ | $2.228$ | $1.761$ | $0.1659$ |

   Neither dominates the other. Both satisfy the claim with absolute constants.
5. **Same skeleton.** Both proofs are instances of the constructor's Prop A(c) mechanism: a bounded orthonormal
   $\psi_2$ block of $L$ functions whose Sidon constant has the maximal order $\sqrt L$, plus about $2^L$ independent
   copies, plus $\ell_\infty$ over the copies, gives a reverse constant $\gtrsim\sqrt L\asymp\sqrt{\log n}$.
   - Stopped walk: $\kappa_{\mathbb R}\ge0.2653\sqrt L$.
   - My block (a symmetric law, so block signs are unnecessary): the test vector $a=m^{-1/2}h_y$ gives
     $\kappa_{\mathbb R}\ge\sigma\sqrt m/3\ge0.309\sqrt m$.

   Since $\kappa\le\sqrt L$ for any orthonormal block, $\sqrt{\log n}$ is the natural limit of this method. This is
   consistent with the constructor's Conj K, about which I claim nothing.
6. **Scope.**
   - The constructor also gives a qualitative route (Prop A + Cor A1, from BL `thm:CE`) and a matching upper bound
     $16\sqrt L$ for its own family (Thm B). I have neither.
   - Prop E was spot-checked and is consistent with my example: in $\ell_\infty^{d}$ the reverse constant is
     $\le2C^2\sqrt{\ln2d}$, and both examples are within a constant factor of that ceiling for their $d$.
   - I add a single infinite system (Remark 4) and a pointwise bound on the $\varphi$-side over all $n_0\approx n$
     Walsh functionals. The constructor's construction would give an infinite system the same way.
7. **Agreements.** The Hölder minoration constant $1/(\sqrt2C^2)$ (constructor (T4), my Remark 2) and the Gaussian-trick
   constants $\sqrt{8/3}$, $\sqrt{64/15}$ (constructor (T2), my Lemma 3) are identical. Both documents observe that
   the $\varphi$-process can violate Sudakov minoration by a factor $\sqrt{\log}$.
8. **Minor, non-fatal points in CONSTRUCTOR.md.**
   - Cor A1 is purely qualitative and rests on an external theorem with non-explicit $C_{BL}$. In BL, the constant
     $6$ in (`eq:RSin`) comes from Spencer's theorem for an $n\times n$ system. For the first $n$ Walsh functions the
     supremum runs over up to $2n$ dyadic atoms, so $6$ should read "an absolute constant". This is immaterial.
   - The rated statements depend on nothing marked NUMERICAL.
