# CONSTRUCTOR — P372: Rademacher-Sidon implies ⊗³-Sidon but not ⊗²-Sidon

Status: **constructor's claims, not yet audited.** AI-generated (hunt worker,
2026-12-21). Both proofs are elementary and self-contained. The only results
quoted from the literature are the converse direction in Corollary 2 and the
facts combined in Corollary 6.

Verdict for P372: **SOLVED-CLAIM.** The two cases go in opposite directions.
For uniformly bounded orthonormal systems, Rademacher-Sidon implies
$\otimes^3$-Sidon (Theorem 1, Corollary 2) but does not imply
$\otimes^2$-Sidon (Theorem 5). Neither claim has been audited.

---

## 1. Conventions

* $(T,m)$ is a probability space; $L_p = L_p(T,m)$; $\|F\|_\infty$ is the
  essential supremum. For $f\in L_1$, $g\in L_\infty$ put
  $\langle f,g\rangle = \int_T fg\,dm$ (bilinear, no complex conjugation).
* Scalars are complex. Results for real systems and real coefficients follow
  (a real system that is RS for real coefficients with constant $\alpha$ is RS
  for complex coefficients with constant $2\alpha$, by taking real and
  imaginary parts of the coefficients).
* $\varepsilon=(\varepsilon_n)$ denotes i.i.d. uniform signs, and
  $\mathbb E_\varepsilon$ the average over them.
* For functions $f_1,\dots,f_k$ on $T$,
  $(f_1\otimes\cdots\otimes f_k)(t_1,\dots,t_k)=f_1(t_1)\cdots f_k(t_k)$ on
  $(T^k,m^{\otimes k})$, and $\psi_n^{\otimes k}=\psi_n\otimes\cdots\otimes\psi_n$.
* $\mu_4=\{1,i,-1,-i\}$. $G=\mu_4^N$ is the finite group with its uniform
  probability; $\mathbb E_z$ averages over $z=(z_1,\dots,z_N)\in G$;
  $\|A\|_{L_2(G)}=(\mathbb E_z|A(z)|^2)^{1/2}$.

**Definitions.** A family $(\psi_n)_{n\in I}\subset L_\infty$ is

* *Rademacher-Sidon (RS)* with constant $\alpha$ if for every finitely supported
  $a$: $\ \sum|a_n|\le\alpha\,\mathbb E_\varepsilon\|\sum\varepsilon_na_n\psi_n\|_\infty$
  (this is (2) of Bourgain–Lewko, with suprema read as essential suprema);
* *$\otimes^k$-Sidon* with constant $K$ if for every finitely supported $a$:
  $\ \sum|a_n|\le K\,\|\sum a_n\psi_n^{\otimes k}\|_{L_\infty(T^k,m^{\otimes k})}$.

## 2. Statements

**Theorem 1.** Let $\psi_1,\dots,\psi_N\in L_\infty$ and
$\varphi_1,\dots,\varphi_N\in L_\infty$ satisfy

1. $\|\varphi_n\|_\infty\le 1$ for all $n$;
2. $\langle\varphi_n,\psi_k\rangle=\delta_{nk}$ for all $n,k$;
3. $\|\psi_n\|_\infty\le C'$ for all $n$;
4. $(\psi_n)$ is RS with constant $\alpha$.

Then for every $a\in\mathbb C^N$
$$\sum_{k=1}^N|a_k|\;\le\;8\,\alpha^4C'^3\,\Big\|\sum_{k=1}^Na_k\,\psi_k\otimes\psi_k\otimes\psi_k\Big\|_{L_\infty(T^3,m^{\otimes3})}.$$

The constant is not optimised and plays no role; what matters is that it
depends only on $\alpha$ and $C'$ (not on $N$).

**Corollary 2 (the case k = 3 of P372).** Let $(\psi_n)_{n\ge1}$ be an
orthonormal system in $L_2(T,m)$ with $\sup_n\|\psi_n\|_\infty\le M<\infty$.
The following are equivalent:

* (i) $(\psi_n)$ is Rademacher-Sidon;
* (ii) $(\psi_n)$ is $\otimes^3$-Sidon;
* (iii) $(\psi_n)$ is $\otimes^k$-Sidon for every $k\ge3$;
* (iv) $(\psi_n)$ is $\otimes^k$-Sidon for some $k\ge 3$.

Quantitatively, RS with constant $\alpha$ implies $\otimes^3$-Sidon with
constant $8\alpha^4M^5$. The same equivalences hold for any uniformly bounded
system that has a uniformly bounded biorthogonal system.

The implication (i) ⇒ (ii) is new. (ii) ⇒ (iii) is Pisier's Remark 1.17,
(iii) ⇒ (iv) is trivial, and (iv) ⇒ (i) is due to Bourgain–Lewko (Slepian's
lemma) and Pisier (Chevet's inequality); see §4.

**Corollary 3.** In the setting of Pisier's Theorem 2.7 (bounded $(\psi_n)$
with a bounded biorthogonal system), $\otimes^4$-Sidon implies
$\otimes^3$-Sidon. (Pisier's Remark 2.8 asks whether $\otimes^4$-Sidon implies
$\otimes^2$-Sidon. By Theorem 5 below the answer is no, already for uniformly
bounded real orthonormal systems.)

*Proof.* By Pisier's Theorem 2.7, $\otimes^4$-Sidon implies RS, and Theorem 1
then gives $\otimes^3$-Sidon (after the normalisation of §4). ∎

**Theorem 1′ (mixed version; same proof).** Let $(T_j,m_j)$, $j=0,1,2$, be
probability spaces. Let $\xi_n,\varphi_n\in L_\infty(T_0)$ with
$\|\varphi_n\|_\infty\le1$, $\langle\varphi_n,\xi_k\rangle=\delta_{nk}$ and
$\|\xi_n\|_\infty\le C_0$. For $j=1,2$, let
$\psi^j_n\in L_\infty(T_j)$ with $\|\psi^j_n\|_\infty\le C_j$, and suppose
$(\psi^j_n)$ is RS with constant $\alpha_j$. Then
$$\sum|a_k|\le 8\,\alpha_1^2\alpha_2^2\,C_0C_1C_2\,\Big\|\sum a_k\,\xi_k\otimes\psi^1_k\otimes\psi^2_k\Big\|_{L_\infty(T_0\times T_1\times T_2)}.$$
Theorem 1 is the case $\xi=\psi^1=\psi^2=\psi$. In Theorem 1′ the first
factor needs no RS property at all, only a bounded biorthogonal system.

**Theorem 5 (the case k = 2 of P372 fails).** For every $L\ge1$, with
$N=2^L-1$, there are a finite probability space $T_L$ and a real orthonormal
system $\psi^{(L)}=(\psi_1,\dots,\psi_{2N})$ on $T_L$ such that

* (a) $|\psi_i|\le\sqrt2$ everywhere;
* (b) $\psi^{(L)}$ is RS with constant $4\sqrt2$ for real coefficients and
  $8\sqrt2$ for complex coefficients;
* (c) the $\otimes^2$-Sidon constant of $\psi^{(L)}$ is at least
  $\sqrt{N/(2\log(4N+4))}$.

Placing the systems $\psi^{(L)}$, $L=1,2,\dots$, on independent coordinates of
$\prod_LT_L$ gives one real orthonormal system $(\varphi_i)_{i\ge1}$ with
$|\varphi_i|\le\sqrt2$ that is RS (constant $8\sqrt2$ for real and $16\sqrt2$
for complex coefficients) and whose two-fold tensor
$(\varphi_i\otimes\varphi_i)$ is not Sidon.

The bound in (c) is optimal up to a factor of order $\sqrt{\log N}$. For any
orthonormal $\psi_1,\dots,\psi_n$ the system $(\psi_i\otimes\psi_i)$ is again
orthonormal, in $L_2(T\times T)$, so
$\sum|a_i|\le\sqrt n\,\|\sum a_i\psi_i\otimes\psi_i\|_2\le\sqrt n\,\|\sum a_i\psi_i\otimes\psi_i\|_\infty$.
The system is explicit (§4A): $f_n=(x_n+w_n(y))/\sqrt2$ and
$g_n=(x_n-w_n(y))/\sqrt2$, where the $w_n$ are the non-trivial Walsh
characters of $\mathbb Z_2^L$ and $x$ ranges over the sign vectors whose Walsh
transform is flat.

**Corollary 6 (both cases of P372).** For uniformly bounded orthonormal
systems,
$$\text{Sidon}\ \Longrightarrow\ \otimes^2\text{-Sidon}\ \Longrightarrow\ \otimes^3\text{-Sidon}\ \Longleftrightarrow\ \otimes^k\text{-Sidon for every }k\ge3\ \Longleftrightarrow\ \text{RS},$$
and neither of the first two implications can be reversed. In particular, RS
implies $\otimes^3$-Sidon but not $\otimes^2$-Sidon, and neither
$\otimes^3$-Sidon nor $\otimes^4$-Sidon implies $\otimes^2$-Sidon. The last
statement answers Pisier's Remark 2.8 negatively.

*Proof.* The first two implications are Pisier's Remark 1.17, quoted in §4
under (ii) ⇒ (iii): take $\Phi_n=\psi_n$, respectively
$\Phi_n=\psi_n\otimes\psi_n$. The equivalences are Corollary 2.
$\otimes^2$-Sidon does not imply Sidon: Pisier's JFAA Theorem 1 gives a
uniformly bounded real orthonormal system that is subgaussian but not Sidon,
and it is $\otimes^2$-Sidon by Pisier's MRL Theorem 1.1. (The JFAA definition
of "subgaussian", $\int e^{|\sum x_n\varphi_n|^2/\beta^2}dm\le e$ whenever
$\sum|x_n|^2\le1$, is MRL's (0.1) with $C=\beta$.)
$\otimes^3$-Sidon does not imply $\otimes^2$-Sidon: the system of Theorem 5
is RS, hence $\otimes^3$-Sidon by Corollary 2, but not $\otimes^2$-Sidon. ∎

## 3. Proof of Theorem 1

Fix $N$ and the data of Theorem 1. Note that $C'\ge1$, because
$1=\langle\varphi_k,\psi_k\rangle\le\|\varphi_k\|_1\|\psi_k\|_\infty\le C'$.
Modify each $\varphi_n$ on a null set so that $|\varphi_n(s)|\le1$ for
**every** $s\in T$. This changes neither 1 nor 2.

### 3.1 Lemma 1 (from signs to $\mu_4$-valued multipliers)

*For every $a\in\mathbb C^N$:
$\ \sum|a_n|\le\alpha\,\mathbb E_z\|\sum_nz_na_n\psi_n\|_\infty$.*

*Proof.* Each $w\in\mu_4$ can be written uniquely as $w=\varepsilon\zeta$ with
$\varepsilon\in\{1,-1\}$ and $\zeta\in\{1,i\}$. Hence the map
$(\varepsilon,\zeta)\mapsto(\varepsilon_n\zeta_n)_n$ is a bijection from
$\{\pm1\}^N\times\{1,i\}^N$ onto $G$. Both sides carry uniform measures of the
same total mass, so the map pushes the uniform probability forward to the
uniform probability of $G$. Therefore
$$\mathbb E_z\Big\|\sum z_na_n\psi_n\Big\|_\infty=\mathbb E_\zeta\,\mathbb E_\varepsilon\Big\|\sum\varepsilon_n(\zeta_na_n)\psi_n\Big\|_\infty\ \ge\ \mathbb E_\zeta\,\alpha^{-1}\sum|\zeta_na_n|=\alpha^{-1}\sum|a_n|,$$
using hypothesis 4 for the coefficient vector $(\zeta_na_n)_n$ and $|\zeta_n|=1$. ∎

### 3.2 Lemma 2 (diagonal interpolation)

*For every $\eta>0$ there are $h_z\in L_1$ ($z\in G$) with
$\|h_z\|_1\le\kappa:=(1+\eta)\alpha$ for all $z$ and*
$$\mathbb E_z\big[z_n\langle h_z,\psi_n\rangle\big]=1\qquad(n=1,\dots,N).$$

Only the diagonal is prescribed: nothing is said about
$\mathbb E_z[z_n\langle h_z,\psi_k\rangle]$ for $n\ne k$.

*Proof.* Let $\mathcal H$ be the set of families $h=(h_z)_{z\in G}$ with
$h_z\in L_1$ and $\|h_z\|_1\le1$ (a product of $|G|=4^N$ unit balls). Define
the linear map $\Lambda:h\mapsto\big(\mathbb E_z[z_n\langle h_z,\psi_n\rangle]\big)_{n=1}^N\in\mathbb C^N$,
and put $\mathcal C=\Lambda(\mathcal H)$. Since $\mathcal H$ is convex and
$\Lambda$ is linear, $\mathcal C$ is convex.

*(a) $\mathcal C$ contains the closed $\ell_1$-ball
$B=\{y\in\mathbb C^N:\sum|y_n|\le1\}$.* Fix $n$ and $\lambda\in\mathbb C$ with
$|\lambda|\le1$. Let $h_z=\lambda\bar z_n\varphi_n$. Then
$\|h_z\|_1\le\|\varphi_n\|_\infty\le1$, and
$\mathbb E_z[z_k\langle h_z,\psi_k\rangle]=\lambda\,\mathbb E_z[z_k\bar z_n]\langle\varphi_n,\psi_k\rangle=\lambda\delta_{kn}$.
So $\lambda e_n\in\mathcal C$. Every point of $B$ is a convex combination of
points $\lambda e_n$ with $|\lambda|\le1$, so $B\subseteq\mathcal C$ by
convexity.

*(b) $p:=\alpha^{-1}(1,\dots,1)$ lies in the closure $\overline{\mathcal C}$.*
Suppose not. Identify $\mathbb C^N$ with $\mathbb R^{2N}$ with the real inner
product $\mathrm{Re}\sum x_n\bar y_n$. The separation theorem for the closed
convex set $\overline{\mathcal C}$ and the point $p$ gives $c\in\mathbb C^N$
with
$$\mathrm{Re}\sum_nc_np_n>\sup_{x\in\mathcal C}\mathrm{Re}\sum_nc_nx_n .$$
For $h\in\mathcal H$,
$\mathrm{Re}\sum_nc_n\Lambda(h)_n=\mathbb E_z\,\mathrm{Re}\langle h_z,F_z\rangle$
with $F_z:=\sum_nc_nz_n\psi_n\in L_\infty$. The $h_z$ can be chosen
independently for different $z$, and on a probability space
$\sup_{\|f\|_1\le1}\mathrm{Re}\langle f,F\rangle=\|F\|_\infty$ for
$F\in L_\infty$. (For "≤" use Hölder. For "≥", given $\delta>0$, take
$f=\overline{\mathrm{sgn}F}\,\mathbf 1_A/m(A)$ with
$A=\{|F|>\|F\|_\infty-\delta\}$, which has positive measure.) Hence the
supremum on the right equals $\mathbb E_z\|F_z\|_\infty$. By Lemma 1 this is
$\ge\alpha^{-1}\sum|c_n|\ge\alpha^{-1}\mathrm{Re}\sum c_n=\mathrm{Re}\sum c_np_n$,
a contradiction.

*(c) Conclusion.* Let $0<\lambda<1$. By (b) choose $p'\in\mathcal C$ with
$\sum_n|p_n-p'_n|\le(1-\lambda)/\lambda$, and put
$q=\frac{\lambda}{1-\lambda}(p-p')$. Then $q\in B\subseteq\mathcal C$ and
$\lambda p=\lambda p'+(1-\lambda)q\in\mathcal C$. With $\lambda=(1+\eta)^{-1}$
we get $h\in\mathcal H$ with $\Lambda(h)=(1+\eta)^{-1}\alpha^{-1}(1,\dots,1)$.
Replace $h_z$ by $(1+\eta)\alpha\,h_z$. ∎

**Notation.** Fix such a family $(h_z)$ and put
$$H_k(z):=\langle h_z,\psi_k\rangle,\qquad \beta_{nk}:=\mathbb E_z[z_nH_k(z)] .$$
Then $|H_k(z)|\le\kappa C'$, so $\|H_k\|_{L_2(G)}\le\kappa C'$, and
$\beta_{kk}=1$. In particular $\kappa C'\ge|\beta_{kk}|=1$.

### 3.3 Lemma 3 (Riesz-product decomposition on $G\times G$)

*Let $c\in\mathbb C^N$ with $|c_n|\le1$ for all $n$, and $0<\epsilon\le1$. Put
$D_c(z,z')=\sum_nc_nz_nz'_n$ on $G\times G$. There are functions
$\tau_c,\rho_c$ on $G\times G$ such that*

* *(L1) $D_c=\tau_c+\rho_c$;*
* *(L2) $\mathbb E_{z,z'}|\tau_c(z,z')|\le4/\epsilon$;*
* *(L3) for all functions $A,B:G\to\mathbb C$,
  $\ \big|\mathbb E_{z,z'}[\rho_c(z,z')A(z)B(z')]\big|\le\frac{\epsilon}{2}\|A\|_{L_2(G)}\|B\|_{L_2(G)}$;*
* *(L4) for fixed $(z,z')$, $\tau_c(z,z')$ and $\rho_c(z,z')$ are polynomials in
  $(c_1,\dots,c_N,\bar c_1,\dots,\bar c_N)$.*

This is the $\mu_4^N$-analogue of the decomposition in the proof of Pisier's
JFAA Lemma 14 (which uses Steinhaus variables on $\mathbb T^N$).

*Proof.* *Characters.* For $e\in\{0,1,2,3\}^N$ let
$\chi_e(z)=\prod_nz_n^{e_n}$. These are the characters of $G$. Since
$\mathbb E[z_n^j]=0$ unless $j\equiv0\pmod 4$, we have
$\mathbb E_z[\chi_e\overline{\chi_{e'}}]=\delta_{ee'}$, so they are
orthonormal in $L_2(G)$, and so are their conjugates. For disjoint
$\beta,\gamma\subseteq[N]$ write $\alpha=\beta\cup\gamma$ and
$\chi_{\beta,\gamma}(z)=\prod_{n\in\beta}z_n\prod_{n\in\gamma}\bar z_n$. This is
$\chi_e$ with $e_n=1$ on $\beta$, $e_n=3$ on $\gamma$ ($\bar z_n=z_n^3$) and
$e_n=0$ elsewhere. So distinct pairs $(\beta,\gamma)$ give distinct, hence
orthonormal, characters, and $\chi_{\beta,\gamma}$ is non-constant iff
$\alpha\ne\emptyset$.

*Expansion.* Put $w_n(z,z')=c_nz_nz'_n$ and
$\nu(z,z')=\prod_{n=1}^N\big(1+\epsilon\,\mathrm{Re}\,w_n(z,z')\big)$. Since
$|\epsilon\,\mathrm{Re}\,w_n|\le1$, we have $\nu\ge0$. Using
$\mathrm{Re}\,w=\frac12(w+\bar w)$ and expanding,
$$\nu=\sum_{\alpha\subseteq[N]}\epsilon^{|\alpha|}2^{-|\alpha|}\sum_{\beta\sqcup\gamma=\alpha}c_{\beta,\gamma}\,\chi_{\beta,\gamma}(z)\chi_{\beta,\gamma}(z'),\qquad c_{\beta,\gamma}=\prod_{n\in\beta}c_n\prod_{n\in\gamma}\bar c_n,$$
because
$\prod_{n\in\beta}w_n\prod_{n\in\gamma}\bar w_n=c_{\beta,\gamma}\chi_{\beta,\gamma}(z)\chi_{\beta,\gamma}(z')$.
Here $|c_{\beta,\gamma}|\le1$. For $\alpha\ne\emptyset$,
$\mathbb E_{z,z'}[\chi_{\beta,\gamma}(z)\chi_{\beta,\gamma}(z')]=(\mathbb E\chi_{\beta,\gamma})^2=0$,
so $\mathbb E\nu=1$, and therefore $\mathbb E|\nu|=1$. The terms with
$|\alpha|=1$ sum to $\epsilon\sum_n\mathrm{Re}\,w_n$.

*First decomposition.* Let $\tau'=(\nu-1)/\epsilon$ and
$\rho'=\sum_n\mathrm{Re}\,w_n-\tau'$. Then $\mathbb E|\tau'|\le2/\epsilon$ and
$$\rho'(z,z')=-\sum_{|\alpha|\ge2}\ \sum_{\beta\sqcup\gamma=\alpha}\lambda_{\beta,\gamma}\,\chi_{\beta,\gamma}(z)\chi_{\beta,\gamma}(z'),\qquad\lambda_{\beta,\gamma}=\epsilon^{|\alpha|-1}2^{-|\alpha|}c_{\beta,\gamma},\quad|\lambda_{\beta,\gamma}|\le\epsilon/4,$$
using $\epsilon\le1$ and $|\alpha|\ge2$. For $A,B:G\to\mathbb C$ put
$\hat A_{\beta,\gamma}=\mathbb E_z[\chi_{\beta,\gamma}(z)A(z)]$, the inner
product of $A$ with the unit vector $\overline{\chi_{\beta,\gamma}}$, and
similarly $\hat B_{\beta,\gamma}$. By Bessel's inequality
$\sum|\hat A_{\beta,\gamma}|^2\le\|A\|_2^2$. Hence, by Cauchy–Schwarz,
$$\big|\mathbb E_{z,z'}[\rho'(z,z')A(z)B(z')]\big|=\Big|\sum\lambda_{\beta,\gamma}\hat A_{\beta,\gamma}\hat B_{\beta,\gamma}\Big|\le\frac\epsilon4\|A\|_2\|B\|_2 .$$

*Removing the conjugate-linear part.* For $\omega\in\mu_4$ write
$\omega z=(\omega z_n)_n$; $z\mapsto\omega z$ is a measure-preserving
bijection of $G$. Define
$$\tau_c(z,z')=\tfrac12\sum_{\omega\in\mu_4}\bar\omega\,\tau'(\omega z,z'),\qquad\rho_c(z,z')=\tfrac12\sum_{\omega\in\mu_4}\bar\omega\,\rho'(\omega z,z').$$
(L1): since $\mathrm{Re}\,w_n(\omega z,z')=\frac12(\omega c_nz_nz'_n+\bar\omega\,\bar c_n\bar z_n\bar z'_n)$,
$$\tau_c+\rho_c=\tfrac12\sum_\omega\bar\omega\sum_n\mathrm{Re}\,w_n(\omega z,z')=\tfrac14\sum_nc_nz_nz'_n\sum_\omega1+\tfrac14\sum_n\bar c_n\bar z_n\bar z'_n\sum_\omega\bar\omega^2=D_c(z,z'),$$
because $\sum_{\omega\in\mu_4}1=4$ and $\sum_{\omega\in\mu_4}\bar\omega^2=1-1+1-1=0$.
(L2): $\mathbb E|\tau_c|\le\frac12\cdot4\cdot\mathbb E|\tau'|\le4/\epsilon$.
(L3): substituting $y=\omega z$,
$\mathbb E_{z,z'}[\rho'(\omega z,z')A(z)B(z')]=\mathbb E_{y,z'}[\rho'(y,z')A(\bar\omega y)B(z')]$,
and $\|A(\bar\omega\,\cdot)\|_2=\|A\|_2$, so
$|\mathbb E[\rho_cAB]|\le\frac12\cdot4\cdot\frac\epsilon4\|A\|_2\|B\|_2$.
(L4) is clear from the formulas. ∎

### 3.4 Assembly

Fix $a\in\mathbb C^N$, $a\ne0$, and unimodular $\theta_n$ with
$\theta_na_n=|a_n|$. Fix $\eta>0$, take $(h_z)$, $\kappa$, $H_k$,
$\beta_{nk}$ as in Lemma 2, and set
$$\epsilon:=\frac1{\kappa^2C'^3}\in(0,1]$$
(recall $\kappa C'\ge1$ and $C'\ge1$). For $s\in T$ let
$c(s)=(\theta_n\varphi_n(s))_n$; then $|c_n(s)|\le1$ for every $s$. Let
$\tau_{c(s)},\rho_{c(s)}$ be given by Lemma 3. Define on $T^3$
$$\mu(s,t,t'):=\mathbb E_{z,z'}\big[\tau_{c(s)}(z,z')\,h_z(t)\,h_{z'}(t')\big]=4^{-2N}\sum_{z,z'\in G}\tau_{c(s)}(z,z')\,h_z(t)\,h_{z'}(t').$$

*Measurability and size.* By (L4), $s\mapsto\tau_{c(s)}(z,z')$ is a
polynomial in the bounded measurable functions $\varphi_n,\bar\varphi_n$, so it
is bounded and measurable. Thus $\mu$ is a finite sum of products of a
bounded measurable function of $s$, an $L_1$ function of $t$ and an $L_1$
function of $t'$. Hence $\mu\in L_1(T^3,m^{\otimes3})$ and, by Tonelli and
(L2),
$$\|\mu\|_{L_1(m^{\otimes3})}\le\int_T\mathbb E_{z,z'}\big[|\tau_{c(s)}(z,z')|\,\|h_z\|_1\|h_{z'}\|_1\big]\,dm(s)\le\kappa^2\sup_s\mathbb E_{z,z'}|\tau_{c(s)}|\le\frac{4\kappa^2}{\epsilon}.$$

*Pairing.* Let $\Psi=\sum_ka_k\,\psi_k\otimes\psi_k\otimes\psi_k\in L_\infty(T^3)$.
Since $\mu$ is a finite sum of products of integrable functions and $\Psi$ is a
finite sum of products of bounded functions, Fubini gives
$$\int_{T^3}\mu\Psi\,dm^{\otimes3}=\sum_ka_k\int_T\psi_k(s)\,\mathbb E_{z,z'}\big[\tau_{c(s)}(z,z')H_k(z)H_k(z')\big]\,dm(s).$$
By (L1), $\tau_{c(s)}=D_{c(s)}-\rho_{c(s)}$. For the $D$-part, independence of
$z$ and $z'$ gives
$$\mathbb E_{z,z'}\big[D_{c(s)}(z,z')H_k(z)H_k(z')\big]=\sum_nc_n(s)\,\mathbb E_z[z_nH_k(z)]\,\mathbb E_{z'}[z'_nH_k(z')]=\sum_n\theta_n\varphi_n(s)\,\beta_{nk}^2,$$
and therefore, by hypothesis 2 and $\beta_{kk}=1$,
$$\int_T\psi_k(s)\sum_n\theta_n\varphi_n(s)\beta_{nk}^2\,dm(s)=\sum_n\theta_n\beta_{nk}^2\,\langle\varphi_n,\psi_k\rangle=\theta_k .$$
**This is the point of the third variable:** the off-diagonal terms
$\theta_n\beta_{nk}^2$, $n\ne k$, which RS does not control, are annihilated by
$\langle\varphi_n,\psi_k\rangle=0$.

For the $\rho$-part, (L3) with $A=B=H_k$ gives, for every $s$,
$|\mathbb E_{z,z'}[\rho_{c(s)}H_k(z)H_k(z')]|\le\frac\epsilon2\|H_k\|_2^2\le\frac\epsilon2\kappa^2C'^2$.
Hence
$$e_k:=\int_T\psi_k(s)\,\mathbb E_{z,z'}\big[\rho_{c(s)}(z,z')H_k(z)H_k(z')\big]\,dm(s)\quad\text{satisfies}\quad|e_k|\le\frac\epsilon2\kappa^2C'^3=\frac12 .$$
Altogether
$\int\mu\Psi=\sum_ka_k(\theta_k-e_k)=\sum_k|a_k|-\sum_ka_ke_k$, so
$$\frac12\sum_k|a_k|\le\Big|\int\mu\Psi\Big|\le\|\mu\|_{L_1}\|\Psi\|_{L_\infty}\le\frac{4\kappa^2}{\epsilon}\|\Psi\|_\infty=4\kappa^4C'^3\|\Psi\|_\infty .$$
Thus $\sum|a_k|\le8(1+\eta)^4\alpha^4C'^3\|\Psi\|_\infty$ for every $\eta>0$.
Letting $\eta\to0$ proves Theorem 1. ∎

*Proof of Theorem 1′.* Apply Lemma 2 separately to $(\psi^1_n)$ on $T_1$ and
to $(\psi^2_n)$ on $T_2$. Lemma 2 used the biorthogonal system only in
part (a), to put an $\ell_1$-ball of positive radius inside $\mathcal C$. For
a general RS system $(\psi^j_n)$, RS with $a=e_n$ gives
$\|\psi^j_n\|_\infty\ge1/\alpha_j>0$. Let
$A_n=\{|\psi^j_n|>\|\psi^j_n\|_\infty/2\}$, a set of positive measure, and
$g_n=\overline{\mathrm{sgn}\,\psi^j_n}\,\mathbf 1_{A_n}/\int_{A_n}|\psi^j_n|$.
Then $\langle g_n,\psi^j_n\rangle=1$, and $h_z=\lambda\bar z_ng_n$ shows that
$\mathcal C$ contains the $\ell_1$-ball of radius $r=\min_n\|g_n\|_1^{-1}>0$.
In part (c) take $\sum|p_n-p'_n|\le r(1-\lambda)/\lambda$. This gives families
$h^{(j)}_z$ with $\|h^{(j)}_z\|_1\le\kappa_j=(1+\eta)\alpha_j$ and
$\beta^{(j)}_{kk}=1$, so $\kappa_jC_j\ge1$; also $C_0\ge1$.

Now repeat §3.4 with $s\in T_0$, $c(s)=(\theta_n\varphi_n(s))_n$, and
$\mu(s,t,t')=\mathbb E_{z,z'}[\tau_{c(s)}(z,z')h^{(1)}_z(t)h^{(2)}_{z'}(t')]$.
Then $\|\mu\|_1\le4\kappa_1\kappa_2/\epsilon$, the $D$-part equals
$\sum_n\theta_n\beta^{(1)}_{nk}\beta^{(2)}_{nk}\langle\varphi_n,\xi_k\rangle=\theta_k$,
and the error satisfies $|e_k|\le C_0\frac\epsilon2\kappa_1C_1\kappa_2C_2$.
Take $\epsilon=(\kappa_1\kappa_2C_0C_1C_2)^{-1}\le1$; then $|e_k|\le\frac12$ and
$\sum|a_k|\le8\kappa_1^2\kappa_2^2C_0C_1C_2\|\Psi\|_\infty$. Let $\eta\to0$. ∎

## 4. Proof of Corollary 2

*Normalisation.* Let $(\psi_n)$ be orthonormal with $\|\psi_n\|_\infty\le M$;
then $M\ge\|\psi_n\|_2=1$. Put $\tilde\varphi_n=\bar\psi_n/M$ and
$\tilde\psi_n=M\psi_n$. Then $\|\tilde\varphi_n\|_\infty\le1$,
$\langle\tilde\varphi_n,\tilde\psi_k\rangle=\int\bar\psi_n\psi_k\,dm=\delta_{nk}$
and $\|\tilde\psi_n\|_\infty\le M^2$. If $(\psi_n)$ is RS with constant
$\alpha$, then $(\tilde\psi_n)$ is RS with constant $\alpha/M$. For every finite
$F\subset\mathbb N$, Theorem 1 applied to $(\tilde\psi_n)_{n\in F}$ and
$(\tilde\varphi_n)_{n\in F}$ gives
$$\sum_{n\in F}|a_n|\le8\Big(\frac\alpha M\Big)^4M^6\,\Big\|\sum_{n\in F}a_nM^3\psi_n^{\otimes3}\Big\|_\infty=8\alpha^4M^5\Big\|\sum_{n\in F}a_n\psi_n^{\otimes3}\Big\|_\infty .$$
This is (i) ⇒ (ii). For a general bounded system with a bounded biorthogonal
system ($\|\psi_n\|_\infty\le C'$, $\|\varphi_n\|_\infty\le C''$), use
$\varphi_n/C''$ and $C''\psi_n$; the constant becomes $8\alpha^4C'^3C''^2$.

*(ii) ⇒ (iii)* (Pisier, MRL Remark 1.17). If $(\Phi_n)$ is Sidon on a
probability space $S$ with constant $K$, and $\delta:=\inf_n\|\psi_n\|_1>0$,
then $(\Phi_n\otimes\psi_n)$ is Sidon on $S\times T$ with constant $K/\delta$.
Indeed, for a.e. fixed $t\in T$, $\sum|a_n\psi_n(t)|\le K\|\sum a_n\psi_n(t)\Phi_n\|_{L_\infty(S)}\le K\|\sum a_n\Phi_n\otimes\psi_n\|_{L_\infty(S\times T)}$.
Integrate in $t$. For orthonormal $\psi$,
$1=\|\psi_n\|_2^2\le\|\psi_n\|_1M$, so $\delta\ge1/M$. In the biorthogonal case,
$1=\langle\varphi_n,\psi_n\rangle\le C''\|\psi_n\|_1$. Induct on $k$.

*(iii) ⇒ (iv)* is trivial.

*(iv) ⇒ (i).* A Sidon system is RS with the same constant: apply the Sidon
inequality to $(\varepsilon_na_n)$ and average over $\varepsilon$. So
$(\psi_n^{\otimes k})$ is RS. By Bourgain–Lewko, arXiv:1504.05290, section
"Tensor-Sidon implies Rademacher-Sidon" (their Theorem 4, proved through a
complex Slepian lemma and a Gaussian-to-Rademacher truncation), a uniformly
bounded complex orthonormal system whose $k$-fold tensor is RS is itself RS.
The same is proved for uniformly bounded systems, with Gaussian randomisation,
in Pisier's MRL Remark 2.6 (Chevet's inequality). Pisier §2 notes that for
bounded systems the Gaussian and sign versions of RS are equivalent. This
direction is not new and is not re-proved here. ∎

## 4A. Proof of Theorem 5

(Written by the hunt coordinator on 21 December 2026 from the constructor's script `check_k2_counterexample.py`, which
fixes the construction and checks it exactly for L = 3, 4. The proof below does not use the script.)

Fix $L\ge1$, $N=2^L-1$, and $Y=\mathbb Z_2^L$ with the uniform probability. Index $n\in\{1,\dots,N\}$ by the non-zero
elements of $\mathbb Z_2^L$ and let $w_n(y)=(-1)^{n\cdot y}$ be the non-trivial characters of $Y$, so
$w_n(y+y')=w_n(y)w_n(y')$, $\mathbb E_yw_n=0$ and $w_nw_k=w_{n+k}$, which is again non-trivial when $n\ne k$
($n+k\ne0$ in $\mathbb Z_2^L$). For $x\in\{-1,1\}^N$ put $S_x(y)=\sum_{n=1}^Nx_nw_n(y)$. Let
$$t=\sqrt{2N\log(4N+4)},\qquad U=\Big\{x\in\{-1,1\}^N:\ \max_{y\in Y}|S_x(y)|\le t\Big\},\qquad p=|U|\,2^{-N}.$$

**Step 1: $p\ge\frac12$.** Let $x$ be uniform on the cube. For fixed $y$ the numbers $x_nw_n(y)$ are i.i.d. uniform
signs, so by Hoeffding's inequality $P(|S_x(y)|>t)\le2e^{-t^2/(2N)}=\frac{2}{4N+4}$. A union bound over the $N+1$
points $y\in Y$ gives $P(x\notin U)\le\frac12$.

**Step 2: symmetries of $U$.** (i) $x\in U\Leftrightarrow-x\in U$, since $S_{-x}=-S_x$. (ii) For $z\in Y$ put
$x\cdot w(z):=(x_nw_n(z))_n$. Then $S_{x\cdot w(z)}(y)=\sum_nx_nw_n(z)w_n(y)=S_x(y+z)$, so
$\max_y|S_{x\cdot w(z)}(y)|=\max_y|S_x(y)|$. Hence $x\mapsto-x$ and $x\mapsto x\cdot w(z)$ are bijections of $U$.

**Step 3: orthonormality and (a).** Let $T=T_L:=U\times Y$ with the uniform probability, $u_n(x,y)=x_n$ and
$v_n(x,y)=w_n(y)$. These $2N$ functions take values in $\{-1,1\}$. We have
$\int v_nv_k=\mathbb E_yw_{n+k}=\delta_{nk}$, $\int u_nv_k=\mathbb E_U[x_n]\,\mathbb E_y[w_k]=0$ and $\int u_n^2=1$. For $n\ne k$ choose $z\in Y$
with $w_{n+k}(z)=-1$, which exists because $w_{n+k}$ is non-trivial. The bijection $x\mapsto x\cdot w(z)$ of $U$
sends $x_nx_k$ to $x_nx_kw_n(z)w_k(z)=-x_nx_k$, so $\int u_nu_k=\mathbb E_U[x_nx_k]=0$. By (i), $\mathbb E_U[x_n]=0$.
So $(u_1,\dots,u_N,v_1,\dots,v_N)$ is orthonormal and consists of mean-zero functions. Define
$$\psi_n=f_n:=\tfrac1{\sqrt2}(u_n+v_n),\qquad\psi_{N+n}=g_n:=\tfrac1{\sqrt2}(u_n-v_n)\qquad(1\le n\le N).$$
The passage from $(u_n,v_n)$ to $(f_n,g_n)$ is an orthogonal transformation for each $n$, so
$\psi^{(L)}=(\psi_1,\dots,\psi_{2N})$ is real, orthonormal and mean zero, and $|\psi_i|\le\frac{2}{\sqrt2}=\sqrt2$
everywhere. This is (a).

**Step 4: (b), RS.** Let $a,b\in\mathbb R^N$ and let $\varepsilon,\varepsilon'$ be independent uniform sign vectors in
$\{-1,1\}^N$; the $2N$ signs $(\varepsilon,\varepsilon')$ are the Rademacher signs of the system $\psi^{(L)}$. Then
$$F:=\sum_n\varepsilon_na_nf_n+\varepsilon'_nb_ng_n=\tfrac1{\sqrt2}\big(A(x)+B(y)\big),\qquad A(x)=\sum_n\alpha_nx_n,\quad B(y)=\sum_n\beta_nw_n(y),$$
with $\alpha_n=\varepsilon_na_n+\varepsilon'_nb_n$ and $\beta_n=\varepsilon_na_n-\varepsilon'_nb_n$. Since $x\in U$ and
$y\in Y$ vary independently, and all points of the finite space $T$ have positive mass,
$$\|F\|_\infty\ge\max_TF=\tfrac1{\sqrt2}\Big(\max_{x\in U}A(x)+\max_{y\in Y}B(y)\Big)\ge\tfrac1{\sqrt2}\max_{x\in U}A(x),$$
because $\max_YB\ge\mathbb E_yB=0$. Define $x^*\in\{-1,1\}^N$ by $x^*_n=\operatorname{sgn}\alpha_n$ if
$\alpha_n\ne0$ and $x^*_n=\varepsilon_n$ if $\alpha_n=0$. If $x^*\in U$ then $\max_UA\ge A(x^*)=\sum|\alpha_n|$; in
every case $\max_UA\ge\mathbb E_UA=0$. Hence
$$\|F\|_\infty\ge\tfrac1{\sqrt2}\,\mathbf 1[x^*\in U]\,\sum_n|\alpha_n| .$$
Put $\delta_n=\varepsilon_n\varepsilon'_n$. Then $\varepsilon$ and $\delta$ are independent uniform sign vectors,
$\alpha_n=\varepsilon_n(a_n+\delta_nb_n)$, so $|\alpha_n|=|a_n+\delta_nb_n|$ depends only on $\delta$, and
$x^*_n=\varepsilon_n\sigma_n$ with $\sigma_n=\sigma_n(\delta)\in\{-1,1\}$. Conditionally on $\delta$, $x^*$ is therefore
uniform on $\{-1,1\}^N$, so $P(x^*\in U\mid\delta)=p$, and
$$\mathbb E\|F\|_\infty\ge\tfrac p{\sqrt2}\,\mathbb E_\delta\sum_n|a_n+\delta_nb_n|=\tfrac p{\sqrt2}\sum_n\tfrac12\big(|a_n+b_n|+|a_n-b_n|\big)=\tfrac p{\sqrt2}\sum_n\max(|a_n|,|b_n|)\ge\tfrac p{2\sqrt2}\sum_n(|a_n|+|b_n|).$$
With $p\ge\frac12$ this is RS with constant $4\sqrt2$ for real coefficients. For complex coefficients $c$, since the
$\psi_i$ are real, $\|\sum\varepsilon_ic_i\psi_i\|_\infty\ge\max(\|\sum\varepsilon_i\operatorname{Re}c_i\,\psi_i\|_\infty,\|\sum\varepsilon_i\operatorname{Im}c_i\,\psi_i\|_\infty)$,
so the expectation is at least $\frac1{4\sqrt2}\max(|\operatorname{Re}c|_1,|\operatorname{Im}c|_1)\ge\frac1{8\sqrt2}|c|_1$.
This is (b).

**Step 5: (c), the two-fold tensor.** Take $a_n=\frac1{2N}$ and $b_n=-\frac1{2N}$, so
$\sum_n(|a_n|+|b_n|)=1$. For $s=(x,y)$, $s'=(x',y')$ in $T$,
$$f_n(s)f_n(s')-g_n(s)g_n(s')=\tfrac12\big[(u_n+v_n)(s)(u_n+v_n)(s')-(u_n-v_n)(s)(u_n-v_n)(s')\big]=u_n(s)v_n(s')+v_n(s)u_n(s')=x_nw_n(y')+w_n(y)x'_n .$$
Hence
$$\Phi(s,s'):=\sum_n\big(a_n\,f_n\otimes f_n+b_n\,g_n\otimes g_n\big)(s,s')=\frac1{2N}\big(S_x(y')+S_{x'}(y)\big),\qquad|\Phi(s,s')|\le\frac{2t}{2N}=\frac tN ,$$
because $x,x'\in U$. So the $\otimes^2$-Sidon constant $K$ of $\psi^{(L)}$ satisfies $1\le K\,t/N$, i.e.
$K\ge N/t=\sqrt{N/(2\log(4N+4))}$, which tends to infinity with $L$. This is (c).

**Step 6: one infinite system.** Let $\Omega=\prod_{L\ge1}T_L$ with the product probability and let $(\varphi_i)_{i\ge1}$
list, for $L=1,2,\dots$, the functions of $\psi^{(L)}$ composed with the $L$-th coordinate projection. All of them have
mean zero and different blocks depend on independent coordinates, so $(\varphi_i)$ is real and orthonormal, and
$|\varphi_i|\le\sqrt2$.
*RS.* Let $(c_i)$ be real and finitely supported, and fix the signs. The signed sum is $\sum_LF_L$, where $F_L$ is a
real mean-zero function of the $L$-th coordinate and only finitely many $F_L$ are non-zero. It is a function of
finitely many coordinates, each in a finite space with all points of positive mass, so its essential supremum is a
maximum, and because the coordinates can be chosen independently $\max\sum F_L=\sum\max F_L$ and
$\min\sum F_L=\sum\min F_L$. Mean zero gives $\max F_L\ge0\ge\min F_L$, so
$$\Big\|\sum_LF_L\Big\|_\infty\ge\tfrac12\Big(\sum_L\max F_L-\sum_L\min F_L\Big)=\tfrac12\sum_L(\max F_L-\min F_L)\ge\tfrac12\sum_L\|F_L\|_\infty .$$
Average over the signs (those of different blocks are independent) and apply Step 4 to each block:
$\mathbb E\|\cdot\|_\infty\ge\frac12\sum_L\frac1{4\sqrt2}|c^{(L)}|_1$. So $(\varphi_i)$ is RS with constant $8\sqrt2$ for
real coefficients, hence $16\sqrt2$ for complex ones.
*Not $\otimes^2$-Sidon.* If the coefficients are supported on block $L$, $\sum c_i\varphi_i\otimes\varphi_i$ depends only on
the two $L$-th coordinates, so its norm is the one computed on $T_L\times T_L$, and by (c) the $\otimes^2$-Sidon constant
of $(\varphi_i)$ is at least $\sqrt{N_L/(2\log(4N_L+4))}$ for every $L$ ($N_L=2^L-1$). So $(\varphi_i\otimes\varphi_i)$ is
not Sidon. ∎

*Consistency with Theorem 1.* The same coefficients are not small in the three-fold tensor: at the diagonal point
$s=(x,0)$, $\sum_n\big(a_nf_n(s)^3+b_ng_n(s)^3\big)=\frac1{2N}\sum_n2^{-3/2}\big((x_n+1)^3-(x_n-1)^3\big)=\sqrt2$, as
$(x+1)^3-(x-1)^3=6x^2+2=8$. The third factor separates the two blocks that the second-order identity merges.

## 5. How this relates to Pisier's proof of the case k ≥ 4

Numbering is that of arXiv:1602.02430v6 (Pisier, *On uniformly bounded
orthonormal Sidon systems*, Math. Res. Lett. 24 (2017)).

* Thm 1.10, Cor 1.11 and Cor 1.12: if $(\varphi^1_n)$, $(\varphi^2_n)$ are
  dominated by a Gaussian sequence and $(\psi^j_n)$ are bounded and
  biorthogonal to them, then $\sum\theta_n\varphi^1_n\otimes\varphi^2_n=t+r$
  with $\|t\|_\wedge$ bounded and $\|r\|_\vee$ small, and so
  $(\psi^1_n\otimes\psi^2_n)$ is Sidon.
* Remark 1.13: only the tensor biorthogonality
  $\langle\varphi^1_n\otimes\varphi^2_n,\psi^1_k\otimes\psi^2_k\rangle=\delta_{nk}$
  is used. For instance, $\psi^1$ biorthogonal to $\varphi^1$ and only
  $\langle\varphi^2_n,\psi^2_n\rangle=1$ suffices.
* Remark 2.5: RS of $\psi$ plus a bounded biorthogonal system implies that
  $\psi\otimes\psi$ has a dominated biorthogonal system,
  $\varphi_n(s)\otimes u(g_n)$.
* Thm 2.7: apply Cor 1.12 with $\psi^1=\psi^2=\psi\otimes\psi$, which gives
  $\otimes^4$ ("2 + 2").

The present proof uses $\psi^1=\psi\otimes\psi$ with the dominated
biorthogonal system $\varphi_n\otimes v(z_n)$, and $\psi^2=\psi$ with the
dominated system $v(z_n)$, which is correct only on the diagonal. Remark 1.13
allows exactly this ("2 + 1"). In the language of §3, $v(z_n)$ corresponds to
$\mathbb E_z[\bar z_n\,\cdot\,]$ applied to $h_z$. Instead of quoting
Thm 1.10 (Gaussian domination, Mehler semigroup, lifting), §3 runs the argument
directly with a Riesz product on $\mu_4^N\times\mu_4^N$, as in JFAA Lemma 14,
and an explicit pairing. Everything is finite-dimensional.

I found no statement of the $\otimes^3$ case in the literature. Pisier states
k = 2, 3 open in the JFAA introduction (arXiv:1704.02969: "While we cannot
decide this for k = 2 or k = 3"), in the survey arXiv:1607.01053 Remark 10.5,
and in his 2016 talk slides. The openness check is in LOG.md.

## 6. What this does and does not settle

**Settled (if the proofs survive audit).** Both cases of P372.

* *k = 3 (positive).* For uniformly bounded orthonormal systems, and more
  generally for bounded systems with a bounded biorthogonal system,
  Rademacher-Sidon ⟺ $\otimes^3$-Sidon ⟺ $\otimes^k$-Sidon for all $k\ge3$. The
  equivalence range in Pisier's Theorem 2.7 goes down from $k\ge4$ to $k\ge3$,
  and $\otimes^4\Rightarrow\otimes^3$.
* *k = 2 (negative).* RS does not imply $\otimes^2$-Sidon (Theorem 5). By
  Corollary 2, neither does $\otimes^3$-Sidon or $\otimes^4$-Sidon. The last
  statement answers Pisier's Remark 2.8 negatively.

**Where the k = 3 argument breaks for k = 2 (context).** With two factors, the
same construction
($\mu_2(t,t')=\mathbb E_{z,z'}[\tau_\theta(z,z')h_z(t)h_{z'}(t')]$ with constant
coefficients $c_n=\theta_n$) gives
$$\langle\mu_2,\psi_k\otimes\psi_k\rangle=\theta_k+\sum_{n\ne k}\theta_n\beta_{nk}^2-e_k,\qquad|e_k|\le\tfrac\epsilon2\kappa^2C'^2,\quad\|\mu_2\|_1\le4\kappa^2/\epsilon .$$
The leakage $L_k(\theta)=\sum_{n\ne k}\theta_n\beta_{nk}^2$ has nothing to
cancel it. RS controls only $\beta_{kk}$. Bessel's inequality gives only
$\sum_n|\beta_{nk}|^2\le\kappa^2C'^2$, which does not make $L_k$ small. The
computation does give a sufficient condition: if for every unimodular $\theta$
some family $(h_z)$ as in Lemma 2 (bounded by $\kappa$, diagonal 1, possibly
depending on $\theta$) has $\max_k|L_k(\theta)|\le1/4$, then $\psi$ is
$\otimes^2$-Sidon with constant $16\kappa^4C'^2$ (take
$\epsilon=(2\kappa^2C'^2)^{-1}$). By Theorem 5 this condition fails, with every
bound independent of $L$, for the systems $\psi^{(L)}$.

The systems of Theorem 5 meet the known constraints on a k = 2 counterexample:
they are not subgaussian uniformly in $L$ (Pisier, Thm 1.1), since
$\sum_n(f_n-g_n)=\sqrt2\sum_nw_n(y)$ equals $\sqrt2N$ at $y=0$, a point of mass
$2^{-L}$, while its $L_2$ norm is $\sqrt{2N}$; and they are not systems of
characters (Rider). The converse of Pisier's second constraint (no
Gaussian-dominated biorthogonal system) fails (§6.1): a $\otimes^2$-Sidon RS
system can lack a Gaussian-dominated biorthogonal system.

**Not settled.**

1. Matricial systems (Pisier §3, §5: $\dot\otimes^4$ for randomly Sidon
   matricial systems) are not treated. The Riesz-product step used here is
   commutative.
2. No claim is made about optimal constants.

### 6.1 A limit of Pisier's route for k = 2 (side result)

Pisier's sufficient condition for $\otimes^2$ (MRL Remark 2.4) is (2.2): for
all complex $N\times N$ matrices $[a_{nk}]$,
$|\sum_na_{nn}|\le c\,\mathbb E\|\sum_ng_n(\sum_ka_{nk}\psi_k)\|_\infty$ ($g_n$
i.i.d. complex standard Gaussians). By his Prop 2.3, (2.2) is equivalent to the existence of a
Gaussian-dominated system biorthogonal to $(\psi_n)$. The next proposition
shows that RS does not imply (2.2), even for unions of two Sidon systems that
are themselves $\otimes^2$-Sidon. So the k = 2 case cannot be proved by
showing that RS implies (2.2). A proof of RS ⟹ $\otimes^2$, if one exists,
must use some other mechanism.

**Proposition 4.** For $N\ge1$ let $T=\{-1,1\}^N\times[0,2\pi)$ with the
product of the uniform probability and normalised Lebesgue measure. Write
$s=(s_1,s_2)$, $r_j(s)=$ the $j$-th coordinate of $s_1$, and
$c_j(s)=\sqrt2\cos(js_2)$. Put
$$f_j=\tfrac1{\sqrt2}(r_j+c_j),\qquad g_j=\tfrac1{\sqrt2}(r_j-c_j)\qquad(1\le j\le N),$$
and let $\psi$ be the system $(f_1,\dots,f_N,g_1,\dots,g_N)$. Then, with
constants independent of $N$ and real coefficients:

* (a) $\psi$ is a real orthonormal system with $\|\psi_n\|_\infty\le(1+\sqrt2)/\sqrt2<2$;
* (b) $(f_j)$ and $(g_j)$ are Sidon with constant $\sqrt2$, and $\psi$ is RS
  with constant $2\sqrt2$;
* (c) $\psi$ is $\otimes^2$-Sidon with constant $6$;
* (d) (2.2) holds for $\psi$ only with
  $c\ge N/\big(\sqrt2\,(2\sqrt{2N\log(2N^3)}+4\pi/N)\big)$, which tends to
  $\infty$. Pisier's $g_n$ are complex standard Gaussians. With real ones the
  factor $\sqrt2$ can be dropped.

*Proof.* (a) $r_j$ and $c_j$ are real, $\int r_jr_k=\int c_jc_k=\delta_{jk}$ and
$\int r_jc_k=0$, so $\int f_jf_k=\int g_jg_k=\delta_{jk}$ and
$\int f_jg_k=\frac12(\delta_{jk}-\delta_{jk})=0$.

*Symmetrisation.* If $\Phi(s)=\sum_jr_j(s)\gamma_j+\delta$, where $\gamma_j$
and $\delta$ do not depend on $s_1$, then the bijection $s_1\mapsto-s_1$ of
the cube and $\max(|x+\delta|,|-x+\delta|)\ge|x|$ give
$\max_{s_1}|\Phi|\ge\max_{s_1}|\sum_jr_j\gamma_j|=\sum_j|\gamma_j|$ for real
$\gamma$. All functions below are continuous in $s_2$ (and $t_2$), and every
point of the cube has positive mass, so essential suprema are suprema.

(b) $\sum_ja_jf_j=\frac1{\sqrt2}(\sum a_jr_j+\sum a_jc_j)$. By symmetrisation
its norm is $\ge\frac1{\sqrt2}\sum|a_j|$. The same holds for $(g_j)$. For RS,
Jensen's inequality in the signs attached to the $g_j$ (whose average
vanishes) gives
$\mathbb E\|\sum\varepsilon_ja_jf_j+\sum\varepsilon'_jb_jg_j\|\ge\mathbb E\|\sum\varepsilon_ja_jf_j\|\ge\frac1{\sqrt2}|a|_1$,
and similarly $\ge\frac1{\sqrt2}|b|_1$.

(c) Let $F(s,t)=\sum_ja_jf_j(s)f_j(t)+b_jg_j(s)g_j(t)$, $p=a+b$, $q=a-b$.
Expanding,
$$F(s,t)=\tfrac12\sum_j\big[p_j\big(r_j(s)r_j(t)+c_j(s)c_j(t)\big)+q_j\big(r_j(s)c_j(t)+c_j(s)r_j(t)\big)\big].$$
For fixed $t$ and $s_2$ this has the form $\sum_jr_j(s)\gamma_j(t)+\delta$ with
$\gamma_j(t)=\frac12(p_jr_j(t)+q_jc_j(t))$. By symmetrisation,
$\|F\|_\infty\ge\sum_j|\gamma_j(t)|$ for every $t$, hence
$\|F\|_\infty\ge\sum_j\mathbb E_t|\gamma_j(t)|$. Since $r_j(t)$ is a uniform
sign independent of $t_2$ and $\frac12(|p+x|+|p-x|)=\max(|p|,|x|)$, we get
$\mathbb E_t|\gamma_j|=\frac12\mathbb E_{t_2}\max(|p_j|,|q_j||c_j(t_2)|)\ge\frac12\max(|p_j|,|q_j|\,\mathbb E|c_j|)$.
Here $\mathbb E|c_j|=2\sqrt2/\pi>\frac12$, and
$\max(x,y/2)\ge\frac13(x+y)$ for $x,y\ge0$. Hence
$\mathbb E_t|\gamma_j|\ge\frac16(|p_j|+|q_j|)\ge\frac16(|a_j|+|b_j|)$.

(d) Take the matrix with rows indexed by $\psi$: row $f_j$ has $+1$ in column
$f_j$ and $-1$ in column $g_j$; rows $g_j$ vanish. Then $\sum a_{nn}=N$ and
$\sum_n\gamma_n\sum_ka_{nk}\psi_k=\sum_j\gamma_{f_j}(f_j-g_j)=2\sum_j\gamma_{f_j}\cos(js_2)$.
For $P(x)=\sum_{j\le N}\gamma_j\cos(jx)$ with i.i.d. standard Gaussians
$\gamma_j$, let $\Gamma$ be the grid of $M=N^3$ equally spaced points. Then
$\|P\|_\infty\le\max_\Gamma|P|+\frac{2\pi}M\sum_jj|\gamma_j|$. Each $P(y)$ is a
centred Gaussian of variance $\le N$, so
$\mathbb E\max_\Gamma|P|\le\sqrt{2N\log(2M)}$, and
$\mathbb E\sum_jj|\gamma_j|\le N^2$. Hence
$\mathbb E\|2P\|_\infty\le2\sqrt{2N\log(2N^3)}+4\pi/N$ for real Gaussians.
For complex Gaussians, Pisier's (1.4) adds a factor $\sqrt2$. So (2.2) forces
$N\le c\sqrt2\,(2\sqrt{2N\log(2N^3)}+4\pi/N)$. ∎

Remarks. (i) $\psi$ is not subgaussian, because
$\sum_j(f_j-g_j)=2\sum_j\cos(js_2)$. So it is not covered by Pisier's Thm 1.1,
and its $\otimes^2$-Sidonicity comes from the common Rademacher factor, not
from domination. (ii) A single infinite system with the same properties is
obtained by placing the blocks for $N=1,2,4,\dots$ on independent coordinates
of a product space. Real mean-zero functions of independent coordinates
satisfy $\|\sum_iF_i\|_\infty\ge\frac12\sum_i\|F_i\|_\infty$, so the RS and
$\otimes^2$ constants change by at most a factor 2. (iii)
`check_prop4.py` (output `check_prop4_output.txt`) illustrates (c) and (d)
numerically for small $N$. It is not part of the proof.

## 7. Sanity checks (not part of the proof)

`sanity_check.py` (output in `sanity_check_output.txt`):

* Part A, exact rational arithmetic: Lemma 3 for $N=2,3$ with several
  coefficient vectors. It checks $\nu\ge0$, $\mathbb E\nu=1$,
  $\tau_c+\rho_c=D_c$ exactly, that the Fourier expansion of $\rho'$ is
  diagonal ($\chi_e(z)\chi_e(z')$ only), supported on $|\alpha|\ge2$, with
  $|\lambda|\le\epsilon/4$.
* Part B, floating point: the whole construction of §3.4 for random small
  systems ($N=3$, $|T|=7$, complex, non-orthonormal, with a bounded
  biorthogonal system) and a diagonal-1 family $(h_z)$ with off-diagonal
  $|\beta_{nk}|$ of order 1. It checks
  $\langle\mu,\psi_k^{\otimes3}\rangle=\theta_k-e_k$ to machine precision, the
  bounds on $|e_k|$ and $\|\mu\|_1$, and the final inequality.

`check_prop4.py` (output in `check_prop4_output.txt`), floating point, for
Proposition 4:

* (c): for $N=2,\dots,6$ and 200 random real coefficient vectors,
  the smallest ratio $\|F\|_\infty/(|a|_1+|b|_1)$ found is about 1.37 (the
  proof gives $\ge1/6$). The sup is over the whole cube times a grid in
  $s_2,t_2$, so it underestimates $\|F\|_\infty$ slightly.
* (d): Monte Carlo estimates of $N/\mathbb E\|2\sum_jg_j\cos(j\cdot)\|_\infty$
  (real Gaussians) for $N=8,32,128,512,2048$ give 0.96, 1.53, 2.51, 4.48, 8.14,
  growing like $\sqrt{N/\log N}$.

## References (each read at the place cited)

* J. Bourgain, M. Lewko, *Sidonicity and variants of Kaczmarz's problem*,
  Ann. Inst. Fourier 67 (2017); arXiv:1504.05290. Definition (2); Theorem 4
  and the section "Tensor-Sidon implies Rademacher-Sidon".
* G. Pisier, *On uniformly bounded orthonormal Sidon systems*, Math. Res. Lett.
  24 (2017); arXiv:1602.02430v6. Thm 1.1, Def 1.6, Thm 1.10, Cor 1.11–1.12,
  Remark 1.13, Remark 1.17, Prop 2.1, Prop 2.3, Remarks 2.4–2.6, Thm 2.7,
  Remark 2.8, Prop 5.4, Thm 5.7 (arXiv numbering; the journal numbering may
  differ).
* G. Pisier, *A note on Sidon sets in bounded orthonormal systems*, J. Fourier
  Anal. Appl. 25 (2019); arXiv:1704.02969. Introduction (k = 2, 3 open),
  Remarks 12–13, Lemma 14, Theorem 15.
* G. Pisier, *Subgaussian sequences in probability and Fourier analysis*,
  arXiv:1607.01053 (survey). Remark 10.5.
* G. Pisier, slides "Sidon sets in bounded orthonormal systems" (Euler
  Mathematical Institute, June 2016; also posted at IAS): "Open question: What
  about k = 2 or k = 3?"
