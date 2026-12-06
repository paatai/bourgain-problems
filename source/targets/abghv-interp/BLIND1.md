# BLIND1 — porous sets with $b_0(E)\gg\log(1/\mathrm{por}\,E)$

**Source.** A. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, *Uniqueness and free
interpolation for logarithmic potentials and the Cauchy problem for the Laplace equation in
$\mathbb R^2$*, GAFA 5 (1995) 529–571, cited as [ABGHV]. Section and formula numbers are the paper's.

**Protocol.** I wrote the section "Independent reconstruction" using only the scanned journal pages
530–552 of [ABGHV] and standard facts about the Poisson kernel and the conjugate function. I wrote it
before opening any other project file about this claim.

---

## Independent reconstruction

### Verdict and main statements

**Verdict: the claim is TRUE.** The conjectured estimate $b_0(E)\asymp\log(1/\mathrm{por}(E))$
(1.5.1, 3.4) is false. There are porous sets with $\mathrm{por}(E)\to0$ and $b_0(E)\ge c\,\mathrm{por}(E)^{-1}$, and
even with $b_0(E)\ge c\,\mathrm{por}(E)^{-2}$. Two explicit families follow, for $0<\delta\le\frac12$.

* **Theorem A (geometric sequences).** Let $E_\delta=\{1\}\cup\{e^{\pm i\pi(1-\delta)^k}:k\ge 0\}$. Then
  $\mathrm{por}(E_\delta)=\dfrac{\delta}{2(1+\delta)}$ exactly, and
  $$b_0(E_\delta)\ \ge\ \frac{4(1-\delta)^2\log\frac1{1-\delta}}{\delta^2}-1\ \ge\ \frac{4(1-\delta)^2}{\delta}-1
  \;=\;\frac{2(1-\delta)^2}{(1+\delta)\,\mathrm{por}(E_\delta)}-1 .$$
  In particular $b_0(E_\delta)\ge 1.4/\mathrm{por}(E_\delta)$ for $\delta\le 1/10$.
* **Theorem B (Cantor shells).** Let $F_\delta$ consist of the point $1$ together with, in every dyadic shell
  $\pi2^{-k}\le|\theta|\le\pi2^{1-k}$ ($k\ge1$), an affine copy of the symmetric Cantor set $C_\delta$ whose
  middle holes have relative length $\delta$ (§3). Then
  $$\frac{\delta}{6+2\delta}\ \le\ \mathrm{por}(F_\delta)\ \le\ \frac{\delta}{6},\qquad
  b_0(F_\delta)\ \ge\ \frac{2\log 2\,(1+2\delta-\delta^2)}{\delta^2}-1\ \ge\ \frac{2\log2}{(6+2\delta)^2\,\mathrm{por}(F_\delta)^2}-1 .$$
  In particular $b_0(F_\delta)\ge 0.035\,\mathrm{por}(F_\delta)^{-2}$ for $\delta\le 1/10$. As $\delta\to0$ the constant
  tends to $\frac{\log 2}{18}\approx0.0385$.

Because $b_0=b_1=b_2$ on $S_0$ ((3) of 0.3.2, proved in 2.5.3 and 2.5.5), the same lower bounds hold for $b_1$ and $b_2$.

**Mechanism.** In the duality (5) of 2.5.2, take $h=P_r$, the Poisson kernel at the
accumulation point $1\in E$. Then $\int|h|=1$, while $\tilde h=Q_r$ (the conjugate Poisson kernel) has
$\int|Q_r|\approx\frac2\pi\log\frac1{1-r}$, which gains $\frac2\pi\log2$ per dyadic scale. Around $1$ the sets are
scale invariant and $\delta$-dense in the right sense. So a step function, constant on the gaps of $E$,
approximates $Q_r$ in $L^1$ with an error per dyadic scale of order $\delta$ for the geometric sequence and
$\delta^2$ for the Cantor shells. The ratio in (5) is therefore of order $\delta^{-1}$, resp. $\delta^{-2}$.
The paper's own lower-bound proof (3.3–3.5) uses a single $\alpha$-arc. The roots of unity $\mathcal E_n$ offer only
$\approx\log_2 n$ dyadic scales above their spacing $2\pi/n$. In both cases the result is only a logarithm (see the
check after Proposition 3, and Remark 4.1).

### 0. Conventions and what is used from [ABGHV]

* $\mathbb T=\{|\zeta|=1\}$, $\zeta=e^{i\theta}$. Points are identified with angles $\theta\in(-\pi,\pi]$.
  $m$ is normalized Lebesgue measure, $dm=d\theta/2\pi$, and $\int f:=\int_{\mathbb T}f\,dm$ as in the paper.
* An *arc* is a closed connected $I\subset\mathbb T$ with non-empty interior ($I=\mathbb T$ is allowed), and $|I|$ is its
  angular length, so $m(I)=|I|/2\pi$. For a closed $E$ put
  $G_E(I):=\sup\{|J|: J\subset I \text{ an open arc},\ J\cap E=\emptyset\}$ (with $\sup\emptyset=0$). The porosity of 0.3 is
  $$\mathrm{por}(E)=\inf_{I}\frac{G_E(I)}{|I|}.$$
  Ratios of $m$-measures equal ratios of angular lengths. Taking $I$ or $J$ open or closed changes nothing. The
  supremum defining $G_E(I)$ is attained, because the components of $\mathrm{int}\,I\setminus E$ are countably many arcs
  of total length $\le|I|$. So "every arc $I$ contains a subarc $J$ free of $E$ with $m(J)\ge c\,m(I)$" holds iff
  $c\le\inf_I G_E(I)/|I|$.
* *Gaps* are the components of $\mathbb T\setminus E$ (the family $\mathcal L$ of 1.4.1). *Step* (2.3.1) is the set of
  real $s\in L^1(m)$ that are constant on every gap and vanish on $E$.
* The conjugate function $\tilde f$ is defined by (5) of 0.4. The real Hardy class (2.2.1) is
  $H^1=\{h\in L^1 \text{ real}:\tilde h\in L^1\}$. If $F$ is analytic near $\overline{\mathbb D}$ and $F(0)\in\mathbb R$, then
  $(\mathrm{Re}\,F|\mathbb T)^{\sim}=\mathrm{Im}\,F|\mathbb T$.
* For $0<r<1$ let $F_r(z)=\frac{1+rz}{1-rz}$ and $\Delta_r(\theta)=1-2r\cos\theta+r^2=(1-r)^2+4r\sin^2\frac\theta2$. Put
  $$P_r(\theta)=\mathrm{Re}\,F_r(e^{i\theta})=\frac{1-r^2}{\Delta_r(\theta)},\qquad Q_r(\theta)=\mathrm{Im}\,F_r(e^{i\theta})=\frac{2r\sin\theta}{\Delta_r(\theta)} .$$
  Since $F_r(0)=1$, we have $\tilde P_r=Q_r$. Also $P_r>0$, $\int P_r=1$, and $P_r\in H^1$ (both $P_r$ and $Q_r$ are smooth).

**Results of [ABGHV] that are used (nothing else is used):**

* **(R1)** $\mathrm{Por}\subset S_0$. This is the Corollary of Bruna's theorem in 1.5; see also the Theorem of §3. So
  $b_0(E)<\infty$ is defined for every porous $E$.
* **(R2)** If $E\in S_0$, $|E|=0$ and $1\in E$, then $b_0(E)$ is the least constant $c$ in (5) of 2.5.2. The chain
  is: 1.4.4 gives $b_0=b_0^a$; 2.1.2 identifies it with the norm of the left inverse of the adjoint; 2.5.1 gives
  formula (4); 2.5.2 shows that the least constants in (4) and (5) coincide. Consequently, for all
  $s\in\mathrm{Step}$, $h\in H^1$ and $c''\in\mathbb R$:
  $$\textbf{(D)}\qquad b_0(E)\Big(\int|h|+\int|s-\tilde h-c''|\Big)\ \ge\ \inf_{c'\in\mathbb R}\int|s-c'| .$$
  This is exactly the inequality the authors use in 3.3 (formula (2) there) to prove (4) of 0.3.2.
* **(R3)** $b_0=b_1=b_2$ on $S_0$ (2.5.3, 2.5.5). This is used only to transfer the bounds to $b_1$ and $b_2$.

Every set below is closed, porous, of measure zero and contains $1$, so (D) applies to it.

### 1. The Poisson-kernel test

**Lemma 1.** Let $0<r<1$.
(a) $Q_r$ is odd and $Q_r>0$ on $(0,\pi)$.
(b) $\int_\alpha^\beta Q_r\,d\theta=\log\frac{\Delta_r(\beta)}{\Delta_r(\alpha)}$.
(c) $|Q_r'(\theta)|\le \frac{2r}{\Delta_r(\theta)}\le\frac{1}{2\sin^2(\theta/2)}$ for $0<|\theta|\le\pi$.

*Proof.* (a) is clear. For (b), note $\Delta_r'=2r\sin\theta$. For (c), $Q_r'(\theta)=\mathrm{Im}\,\frac{d}{d\theta}F_r(e^{i\theta})$ and
$\big|\frac{d}{d\theta}F_r(e^{i\theta})\big|=|F_r'(e^{i\theta})|=\frac{2r}{|1-re^{i\theta}|^2}=\frac{2r}{\Delta_r(\theta)}$; also $\Delta_r(\theta)\ge4r\sin^2\frac\theta2$. $\square$

**Lemma 2 (cost of one gap).** If $0<a<b\le\pi$, $d=b-a$ and $c=\frac{a+b}2$, then
$$\frac1{2\pi}\int_a^b|Q_r(\theta)-Q_r(c)|\,d\theta\ \le\ \frac{d^2}{16\pi\sin^2(a/2)} .$$

*Proof.* For $\theta\in[a,b]$ we have $\theta/2\in(0,\pi/2]$, hence $\sin\frac\theta2\ge\sin\frac a2$. By Lemma 1(c) and the
mean value theorem, $|Q_r(\theta)-Q_r(c)|\le|\theta-c|/(2\sin^2\frac a2)$. Finally $\int_a^b|\theta-c|\,d\theta=d^2/4$. $\square$

**Proposition 3 (Poisson test).** Let $E\subset\mathbb T$ be closed and porous, with $|E|=0$, $\pm1\in E$ and
$\overline E=E$ (invariance under $\zeta\mapsto\bar\zeta$). Let $0<\rho<1$ with $e^{i\rho}\in E$. Let $\mathcal L_\rho$ be the set of
gaps contained in $U_+=\{\rho<\theta<\pi\}$, and write $\ell=(a_\ell,b_\ell)$ and $d_\ell=b_\ell-a_\ell$ for $\ell\in\mathcal L_\rho$. Put
$$\Sigma_\rho:=\frac1{8\pi}\sum_{\ell\in\mathcal L_\rho}\frac{d_\ell^2}{\sin^2(a_\ell/2)} .$$
Then
$$b_0(E)\ \ge\ \frac{\frac2\pi\log\frac1\rho-\Sigma_\rho}{1+\frac{\log 2}{\pi}+\Sigma_\rho}.$$

*Proof.* Conjugation permutes the gaps. Since $\pm1,e^{\pm i\rho}\in E$, every gap lies in exactly one of
$U_\pm=\{\rho<\pm\theta<\pi\}$ and $V_\pm=\{0<\pm\theta<\rho\}$, and the gaps in $U_-$ are the conjugates $\bar\ell$ of the
$\ell\in\mathcal L_\rho$. Put $r:=1-\rho$, $h:=P_r$ and $c_\ell:=\frac{a_\ell+b_\ell}2$. Define $s=Q_r(c_\ell)$ on $\ell\in\mathcal L_\rho$,
$s=-Q_r(c_\ell)$ on $\bar\ell$, and $s=0$ on $V_+\cup V_-\cup E$. Then $s$ is real, bounded by $\max|Q_r|$, constant on every
gap and zero on $E$, so $s\in\mathrm{Step}$. Moreover $s(\bar\zeta)=-s(\zeta)$.

*Denominator.* Since $|E|=0$ and $s,Q_r$ are odd, Lemma 2 and Lemma 1(b) give
$$\int|s-Q_r|=\frac{2}{2\pi}\sum_{\ell\in\mathcal L_\rho}\int_{a_\ell}^{b_\ell}|Q_r-Q_r(c_\ell)|\,d\theta+\frac{2}{2\pi}\int_0^\rho Q_r\,d\theta
\ \le\ \Sigma_\rho+\frac1\pi\log\frac{\Delta_r(\rho)}{\Delta_r(0)} .$$
Here $\Delta_r(0)=\rho^2$ and $\Delta_r(\rho)=\rho^2+4r\sin^2\frac\rho2\le(1+r)\rho^2$, so the last term is at most $\frac1\pi\log(1+r)<\frac{\log2}\pi$.
With $\int|h|=1$, $\tilde h=Q_r$ and $c''=0$:
$$\int|h|+\int|s-\tilde h-c''|\ <\ 1+\frac{\log2}{\pi}+\Sigma_\rho .$$

*Numerator.* $\varphi(c)=\int|s-c|$ is convex, and it is even because $s$ is odd and $m$ is conjugation invariant.
Hence $\inf\varphi=\varphi(0)=\int|s|$. Using $|s|\ge|Q_r|-|s-Q_r|$ on $U_+\cup U_-$ together with $\Delta_r(\pi)=(1+r)^2$:
$$\int|s|\ \ge\ \frac1\pi\log\frac{\Delta_r(\pi)}{\Delta_r(\rho)}-\Sigma_\rho\ \ge\ \frac1\pi\log\frac{(1+r)^2}{(1+r)\rho^2}-\Sigma_\rho\ \ge\ \frac2\pi\log\frac1\rho-\Sigma_\rho .$$
Now apply (D). If the numerator is $\le0$ there is nothing to prove. $\square$

*Check against the paper.* Take $E=\mathcal E_n$ ($n$ even) and $\rho=2\pi/n$. The gaps in $U_+$ are
$(2\pi k/n,2\pi(k+1)/n)$, and $\sin(\pi k/n)\ge 2k/n$, so $\Sigma_\rho\le\frac1{8\pi}\sum_k\frac{\pi^2}{k^2}=\frac{\pi^3}{48}$. Proposition 3
then gives $b_0(\mathcal E_n)\ge 0.34\log n-1$. This is the logarithmic order of (4) and of the experiments with
$\mathcal E_n$ cited in 1.5.1, so Proposition 3 is consistent with the paper.

### 2. Theorem A: geometric sequences, $b_0\gtrsim\mathrm{por}^{-1}$

Fix $0<\delta\le\frac12$, $q:=1-\delta$, $\theta_k:=\pi q^k$ ($k\ge0$, so $\theta_0=\pi$), and
$$E_\delta:=\{1\}\cup\{e^{i\theta_k},e^{-i\theta_k}:k\ge0\}.$$
The set $E_\delta$ is countable, so $|E_\delta|=0$. It is closed, since its only accumulation point is $1\in E_\delta$. It contains
$\pm1$ and is conjugation invariant. Its gaps are $\ell_k^{+}=(\theta_{k+1},\theta_k)$ and $\ell_k^-=-\ell_k^+$, of length
$\theta_k-\theta_{k+1}=\delta\theta_k$ ($k\ge0$).

**Theorem A.** (i) $\mathrm{por}(E_\delta)=\frac{\delta}{2(1+\delta)}$.
(ii) $b_0(E_\delta)\ge\frac{4q^2\log(1/q)}{\delta^2}-1\ge\frac{4(1-\delta)^2}{\delta}-1$.
(iii) Consequently $b_0(E_\delta)\ge\frac{2(1-\delta)^2}{(1+\delta)\,\mathrm{por}(E_\delta)}-1$, and $b_0(E_\delta)\ge1.4/\mathrm{por}(E_\delta)$ when $\delta\le1/10$.

*Proof of (i), lower bound.* Let $I$ be an arc with $\lambda=|I|$. If $\mathrm{int}\,I\cap E_\delta=\emptyset$, then $G(I)=\lambda$. Otherwise
there are four cases.

*Case 1: $\pm1\notin\mathrm{int}\,I$.* Then $\mathrm{int}\,I$ lies in an open half circle. By symmetry,
$I=\{\alpha\le\theta\le\beta\}$ with $0\le\alpha<\beta\le\pi$. Let $j$ be the least $k$ with $\theta_k\in(\alpha,\beta)$. Then
$(\theta_j,\beta)$ is free of $E_\delta$. If $\theta_{j+1}\le\alpha$, then $\mathrm{int}\,I\cap E_\delta=\{\theta_j\}$ and one of the two free
pieces has length $\ge\lambda/2$. If $\theta_{j+1}>\alpha$, the whole gap $\ell_j^+$ (of length $\delta\theta_j$) lies in $I$, so
$G(I)\ge\max(\beta-\theta_j,\delta\theta_j)$. Since $\lambda\le\beta=(\beta-\theta_j)+\theta_j$, either $\beta-\theta_j\ge\frac{\delta\lambda}{1+\delta}$ or
$\theta_j>\frac{\lambda}{1+\delta}$. In all sub-cases $G(I)\ge\frac{\delta\lambda}{1+\delta}$.

*Case 2: $1\in\mathrm{int}\,I$, $-1\notin\mathrm{int}\,I$.* Write $I=\{-\alpha\le\theta\le\beta\}$ with $0<\alpha,\beta\le\pi$. By symmetry
$\beta\ge\alpha$, so $\beta\ge\lambda/2$. Apply Case 1 to $\{0\le\theta\le\beta\}\subset I$: $G(I)\ge\frac{\delta\beta}{1+\delta}\ge\frac{\delta\lambda}{2(1+\delta)}$.

*Case 3: $-1\in\mathrm{int}\,I$, $1\notin\mathrm{int}\,I$.* Write $I=\{\pi-\alpha\le\theta\le\pi+\beta\}$ with $\alpha\ge\beta$ by symmetry.
Apply Case 1 (or the free case) to $\{\pi-\alpha\le\theta\le\pi\}$: $G(I)\ge\frac{\delta\alpha}{1+\delta}\ge\frac{\delta\lambda}{2(1+\delta)}$.

*Case 4: $\pm1\in\mathrm{int}\,I$.* Then $I$ contains a closed half circle, because $\mathbb T\setminus I$ is a connected set
avoiding $\pm1$. Hence $I$ contains $\ell_0^+$ or $\ell_0^-$, and $G(I)\ge\delta\pi\ge\delta\lambda/2$.

So $\mathrm{por}(E_\delta)\ge\frac{\delta}{2(1+\delta)}$.

*Upper bound.* For $j\ge0$ let $\beta_j:=\theta_j(1-\delta^2)=(1+\delta)\theta_{j+1}\in(\theta_{j+1},\theta_j)$ and
$I_j:=\{|\theta|\le\beta_j\}$. The components of $\mathrm{int}\,I_j\setminus E_\delta$ are the gaps $\ell_k^\pm$ with $k\ge j+1$ (lengths
$\le\delta\theta_{j+1}$) and the two pieces $(\theta_{j+1},\beta_j)$ and $(-\beta_j,-\theta_{j+1})$, each of length $\delta\theta_{j+1}$. So
$G(I_j)=\delta\theta_{j+1}$ and $|I_j|=2(1+\delta)\theta_{j+1}$, which gives the ratio $\frac{\delta}{2(1+\delta)}$. $\square$

*Proof of (ii).* By (i), $E_\delta$ is porous, so Proposition 3 applies with $\rho=\theta_K$ for any $K$ with $\theta_K<1$. Then
$\mathcal L_\rho=\{\ell_k^+:0\le k\le K-1\}$, with $a=\theta_{k+1}$ and $d=\delta\theta_k=\frac\delta q\theta_{k+1}$. Put $\kappa(x):=(x/\sin x)^2$;
then $\kappa\in[1,\pi^2/4]$ on $(0,\pi/2]$ and $\kappa(x)\to1$ as $x\to0$. We get
$\frac{d^2}{\sin^2(a/2)}=\frac{4\delta^2}{q^2}\kappa(\theta_{k+1}/2)$, so
$$\Sigma_{\theta_K}=\frac{\delta^2}{2\pi q^2}\sum_{k=1}^{K}\kappa(\theta_k/2),\qquad \log\frac1{\theta_K}=K\log\frac1q-\log\pi .$$
Since $\theta_k\to0$, Cesàro gives $\frac1K\sum_{k\le K}\kappa(\theta_k/2)\to1$. Letting $K\to\infty$ in Proposition 3:
$$b_0(E_\delta)\ \ge\ \lim_{K\to\infty}\frac{\frac2\pi(K\log\frac1q-\log\pi)-\Sigma_{\theta_K}}{1+\frac{\log2}\pi+\Sigma_{\theta_K}}
=\frac{\frac2\pi\log\frac1q}{\delta^2/(2\pi q^2)}-1=\frac{4q^2\log(1/q)}{\delta^2}-1 .$$
Finally $\log\frac1q=-\log(1-\delta)\ge\delta$. $\square$

*Proof of (iii).* Substitute $\delta=2(1+\delta)\,\mathrm{por}(E_\delta)$ from (i). For $\delta\le1/10$ we have
$\frac{2(1-\delta)^2}{1+\delta}\ge1.4727$ and $1\le0.0455/\mathrm{por}$, which gives $b_0\ge1.42/\mathrm{por}$. $\square$

### 3. Theorem B: Cantor shells, $b_0\gtrsim\mathrm{por}^{-2}$

#### 3.1 The Cantor set $C_\delta$

Let $0<\delta\le\frac12$ and $L_n=\big(\frac{1-\delta}2\big)^n$. Start from $\mathcal K_0=\{[0,1]\}$. Each $K=[a,b]\in\mathcal K_n$ (with $b-a=L_n$)
has two children $K'=[a,a+L_{n+1}]$ and $K''=[b-L_{n+1},b]$ in $\mathcal K_{n+1}$, and a hole
$H(K)=(a+L_{n+1},\,b-L_{n+1})$ of length $L_n-2L_{n+1}=\delta L_n$. Put $\mathcal K=\bigcup_n\mathcal K_n$ and
$C_\delta=\bigcap_n\bigcup\mathcal K_n$. For a closed $F\subset\mathbb R$ and a compact interval $J$, let $G_F(J)$ be the
supremum of the lengths of open intervals in $J\setminus F$.

**Lemma 4.**
(C1) $C_\delta$ is compact and symmetric under $x\mapsto1-x$, contains all endpoints of intervals in $\mathcal K$, and
$|C_\delta|=\lim(1-\delta)^n=0$. Moreover $[0,1]\setminus C_\delta=\bigsqcup_{K\in\mathcal K}H(K)$. For $K=[a,a+L_n]\in\mathcal K_n$ we have
$C_\delta\cap K=a+L_nC_\delta$, and the holes inside $K$ are the sets $a+L_nH$, $H$ a hole of $C_\delta$. Finally
$\sum_{K\in\mathcal K}|H(K)|^2=\delta^2\sum_n2^nL_n^2=\delta^2\sigma(\delta)$ with $\sigma(\delta):=\frac{2}{1+2\delta-\delta^2}\le2$.
(C2) For $0<x\le1$: $G_{C}([0,x])\ge\frac{\delta x}{1+\delta}$ and $G_C([1-x,1])\ge\frac{\delta x}{1+\delta}$.
(C3) For every compact interval $J\subset[0,1]$ with $|J|=\lambda>0$: $G_C(J)\ge\frac{\delta\lambda}{1+2\delta}$.

*Proof.* (C1) is standard. If $x\notin C_\delta$, take the last $n$ with $x\in\bigcup\mathcal K_n$; then $x\in H(K)$ for the
$K\in\mathcal K_n$ containing $x$. Holes are disjoint from $\bigcup\mathcal K_{n+1}$, the construction inside $K$ is the affine
image of the whole construction, and $\sum_n\big(\frac{(1-\delta)^2}{2}\big)^n=\sigma(\delta)$.

(C2) Choose $n\ge1$ with $L_n\le x\le L_{n-1}$. The interval $[0,L_{n-1}]\in\mathcal K_{n-1}$ has the hole $(L_n,L_{n-1}-L_n)$ of
length $\delta L_{n-1}$, and $[0,L_n]$ has a hole of length $\delta L_n$. If $x\ge L_{n-1}-L_n$, the first hole lies in
$[0,x]$ and $G\ge\delta L_{n-1}\ge\delta x$. Otherwise $(L_n,x)$ is free and $G\ge\max(x-L_n,\delta L_n)$. If $x\ge(1+\delta)L_n$ this is
$\ge x-\frac{x}{1+\delta}=\frac{\delta x}{1+\delta}$; if not, it is $\ge\delta L_n>\frac{\delta x}{1+\delta}$. The second inequality follows by symmetry.

(C3) If $\mathrm{int}\,J\cap C_\delta=\emptyset$, then $G=\lambda$. Otherwise let $K\in\mathcal K_n$ be the smallest element of $\mathcal K$
containing $J$. The elements of $\mathcal K$ containing $J$ form a finite chain because their lengths are $\ge\lambda$. Then
$J\not\subset K'$ and $J\not\subset K''$, so $J$ meets $H=H(K)$. If $J$ meets both $K'$ and $K''$, then $J\supset H$ and
$G\ge\delta L_n\ge\delta\lambda$. Suppose $J=[x,y]$ meets $K'=[a,p]$ but not $K''$. Then $x\le p<y$, $(p,y)\subset H$ is free,
and $[x,p]$ is a final segment of $K'$. By (C2) transported by (C1), $G\ge\max\big(y-p,\ \frac{\delta}{1+\delta}(p-x)\big)$. For
$t>0$ one has $\max(Y,tX)\ge\frac{t}{1+t}(X+Y)$, and with $t=\frac\delta{1+\delta}$ we get $G\ge\frac{\delta\lambda}{1+2\delta}$. The case where $J$ meets
$K''$ but not $K'$ is symmetric. $\square$

#### 3.2 The set $F_\delta$

For $k\ge1$ let $S_k=\{\pi2^{-k}\le\theta\le\pi2^{1-k}\}$, so $|S_k|=\pi2^{-k}$. Let $\psi_k(x)=\pi2^{-k}(1+x)$, an affine bijection
$[0,1]\to S_k$. Put $u_k:=\pi2^{-k-1}$, so that $S_k=[2u_k,4u_k]$ and $S_{k+1}=[u_k,2u_k]$. Define
$$\Theta:=\{0\}\cup\bigcup_{k\ge1}\big(\psi_k(C_\delta)\cup-\psi_k(C_\delta)\big),\qquad F_\delta:=\{e^{i\theta}:\theta\in\Theta\}.$$
Consecutive shells share only their common endpoint, which belongs to both Cantor copies, so $\Theta\cap S_k=\psi_k(C_\delta)$.
For every $\varepsilon>0$, $\Theta\cap[\varepsilon,\pi]$ is a finite union of compact sets, and $0\in\Theta$; hence $F_\delta$ is closed. It
has measure zero, is conjugation invariant, and contains $1$ and $-1=e^{i\psi_1(1)}$. Its gaps in the upper half circle are the
arcs $\psi_k(H)$, $H$ a hole of $C_\delta$, $k\ge1$. Since $\psi_k$ scales lengths by $|S_k|$, Lemma 4 gives, for arcs:

* (S1) $I\subset S_k$ $\Rightarrow$ $G(I)\ge\frac{\delta|I|}{1+2\delta}$.
* (S2) $I$ an initial or final segment of $S_k$ $\Rightarrow$ $G(I)\ge\frac{\delta|I|}{1+\delta}$.
* (S3) $G(S_k)=\delta|S_k|$.

The same holds for the mirror shells $-S_k$.

#### 3.3 Porosity of $F_\delta$

**Lemma 5.** If $I=\{\alpha\le\theta\le\beta\}$ with $0\le\alpha<\beta\le\pi$, then $G(I)\ge\frac{\delta(\beta-\alpha)}{3+\delta}$.

*Proof.* Let $\lambda=\beta-\alpha$, and let $k\ge1$ be the unique index with $\beta\in(2u_k,4u_k]$.
(i) If $\alpha\ge2u_k$, then $I\subset S_k$ and (S1) gives $G\ge\frac{\delta\lambda}{1+2\delta}\ge\frac{\delta\lambda}{3+\delta}$.
(ii) If $u_k\le\alpha<2u_k$, then $I$ is the union of a final segment of $S_{k+1}$ (length $x$) and an initial segment of
$S_k$ (length $y$). By (S2), $G\ge\frac{\delta\max(x,y)}{1+\delta}\ge\frac{\delta\lambda}{2+2\delta}\ge\frac{\delta\lambda}{3+\delta}$.
(iii) If $\alpha<u_k$, then $I\supset S_{k+1}$ and $I\supset[2u_k,\beta]$. Let $y=\beta-2u_k\in(0,2u_k]$. By (S3) and (S2),
$G\ge\max\big(\delta u_k,\frac{\delta y}{1+\delta}\big)$, and $\lambda\le\beta=2u_k+y$. If $y\le(1+\delta)u_k$, then $\lambda\le(3+\delta)u_k$ and
$G\ge\delta u_k\ge\frac{\delta\lambda}{3+\delta}$. If $y>(1+\delta)u_k$, then $\lambda<\frac{3+\delta}{1+\delta}y$ and $G\ge\frac{\delta y}{1+\delta}>\frac{\delta\lambda}{3+\delta}$. $\square$

**Proposition 6.** $\frac{\delta}{6+2\delta}\le\mathrm{por}(F_\delta)\le\frac{\delta}{6}$.

*Proof.* *Lower bound.* Let $I$ be an arc with $\lambda=|I|$.
If $\pm1\notin\mathrm{int}\,I$, then $I$ lies in a closed half circle, and Lemma 5 or its mirror gives $G\ge\frac{\delta\lambda}{3+\delta}$.
If $1\in\mathrm{int}\,I$ and $-1\notin\mathrm{int}\,I$, write $I=\{-\alpha\le\theta\le\beta\}$ with $\beta\ge\alpha$ by symmetry. Lemma 5 applied
to $[0,\beta]$ gives $G\ge\frac{\delta\beta}{3+\delta}\ge\frac{\delta\lambda}{2(3+\delta)}$.
If $-1\in\mathrm{int}\,I$ and $1\notin\mathrm{int}\,I$, the point $-1$ splits $I$ into two arcs with endpoint $-1$, each in a
closed half circle. Lemma 5 (or its mirror) applied to the longer one, of length $\ge\lambda/2$, gives the same bound.
If $\pm1\in\mathrm{int}\,I$, then $I$ contains a closed half circle, hence $S_1$ or $-S_1$, and $G\ge\delta\pi/2\ge\delta\lambda/4$.
In every case $G(I)\ge\frac{\delta\lambda}{6+2\delta}$.

*Upper bound.* Let $k\ge1$ and $I_k=\{|\theta|\le3u_k\}$; note $3u_k<\pi$. In $(0,3u_k)$ the free components are:
* the holes of $S_j$ for $j\ge k+1$, of length $\le\delta|S_j|\le\delta u_k$;
* inside $[2u_k,3u_k]=\psi_k([0,\tfrac12])$, the images of the holes of $C_\delta\cap[0,L_1]$, of length $\le2u_k\delta L_1<\delta u_k$;
* the piece $\psi_k((L_1,\tfrac12))$ of $\psi_k(H([0,1]))$, of length $2u_k(\tfrac12-L_1)=\delta u_k$.

The mirror side is the same. Hence $G(I_k)=\delta u_k$, and since $|I_k|=6u_k$ the ratio is $\delta/6$. $\square$

#### 3.4 Lower bound for $b_0(F_\delta)$

**Theorem B.** (i) $\frac{\delta}{6+2\delta}\le\mathrm{por}(F_\delta)\le\frac\delta6$.
(ii) $b_0(F_\delta)\ge\frac{4\log2}{\sigma(\delta)\,\delta^2}-1=\frac{2\log2\,(1+2\delta-\delta^2)}{\delta^2}-1\ge\frac{2\log2}{\delta^2}-1$.
(iii) $b_0(F_\delta)\ge\frac{2\log 2}{(6+2\delta)^2\mathrm{por}(F_\delta)^2}-1$. In particular $b_0(F_\delta)\ge0.035\,\mathrm{por}(F_\delta)^{-2}$ for $\delta\le\frac1{10}$.

*Proof.* (i) is Proposition 6. For (ii), take $M\ge2$ and $\rho_M=\pi2^{-M}<1$; then $e^{i\rho_M}=e^{i\psi_M(0)}\in F_\delta$. The set
$\mathcal L_{\rho_M}$ consists of the gaps $\psi_k(H)$ with $1\le k\le M$. A gap coming from a stage-$n$ hole in shell $k$ has
$d=\pi2^{-k}\delta L_n$ and $a\ge\pi2^{-k}$, so $\frac{d^2}{\sin^2(a/2)}\le\frac{\pi^24^{-k}\delta^2L_n^2}{\sin^2(\pi2^{-k-1})}=4\delta^2L_n^2\,\kappa(\pi2^{-k-1})$. There are $2^n$ such holes,
so by (C1)
$$\Sigma_{\rho_M}\le e_M:=\frac{\delta^2\sigma(\delta)}{2\pi}\sum_{k=1}^M\kappa(\pi2^{-k-1}),\qquad \log\frac1{\rho_M}=M\log2-\log\pi .$$
The map $x\mapsto\frac{A-x}{B+x}$ is decreasing, so Proposition 3 gives
$b_0(F_\delta)\ge\frac{\frac2\pi(M\log2-\log\pi)-e_M}{1+\frac{\log2}\pi+e_M}$ for every $M$. Since $\kappa(\pi2^{-k-1})\to1$, we have $e_M/M\to\frac{\delta^2\sigma}{2\pi}$, and
letting $M\to\infty$:
$$b_0(F_\delta)\ \ge\ \frac{\frac2\pi\log2}{\delta^2\sigma/(2\pi)}-1=\frac{4\log2}{\sigma(\delta)\delta^2}-1 .$$
For (iii), use $\delta\le(6+2\delta)\mathrm{por}(F_\delta)$ from (i). For $\delta\le\frac1{10}$, $(6+2\delta)^2\le38.44$ and
$1\le\mathrm{por}^{-2}/3600$, so $b_0\ge(0.03606-0.00028)\,\mathrm{por}^{-2}$. $\square$

*Explicit finite-$M$ form.* On $(0,\pi/4]$ we have $\kappa(x)\le1+x^2/2$: write $\sin x\ge x(1-y)$ with $y=x^2/6<0.11$, and note
$(1+3y)(1-y)^2=1+y-5y^2+3y^3\ge1$. Hence $\sum_{k\le M}\kappa(\pi2^{-k-1})\le M+\pi^2/24$, and for every $M\ge2$
$$b_0(F_\delta)\ \ge\ \frac{4(M\log2-\log\pi)-\sigma\delta^2(M+\pi^2/24)}{2\pi+2\log2+\sigma\delta^2(M+\pi^2/24)} .$$

### 4. Remarks

**4.1 Consequences.** By Theorem B, any estimate $b_0(E)\le\Psi(\mathrm{por}\,E)$ valid for all porous $E$ must have
$\Psi(p)\ge c\,p^{-2}$ as $p\to0$. Such a $\Psi$ exists, since the proofs in 1.5 and §3 give $b_0<\infty$ through Bruna's
theorem, but no explicit form is known to me. The paper's lower bound (4) comes from a single $\alpha$-arc, using
Sublemma 1's $f_{\gamma,\beta}$ with gain $\log(\beta/\gamma)$. Proposition 3 instead uses an accumulation point with
infinitely many scales. Porosity sees only the worst scale. $b_0$ sees how many scales cooperate, and the size of
the step-approximation error per scale.

**4.2 Limits of the single-Poisson-kernel test (side remark, not needed for the claim).** For any closed $E$
with $\mathrm{por}(E)=p$, any centre and any $r$, the pair $(s,P_r)$ in (D) gives a ratio $\le C/p^2$. Sketch:
$\inf_{c'}\int|s-c'|\le\int|s-Q_r-c''|+\frac2\pi\log\frac{1+r}{1-r}$. By porosity, each dyadic arc
$\{\pi2^{-j-1}\le\theta\le\pi2^{-j}\}$ with $\pi2^{-j-1}\ge4(1-r)$ contains a free arc of length $\ge p\pi2^{-j-1}$. On it, $Q_r$
is monotone with $|Q_r'|\gtrsim\theta^{-2}$, so every step function pays $\gtrsim p^2$ there. Summing over the
$\asymp\log\frac1{1-r}$ arcs gives $\int|s-Q_r-c''|\gtrsim p^2\log\frac1{1-r}-C$, and the ratio is $\lesssim p^{-2}$. So $\mathrm{por}^{-2}$ is
the natural limit of this particular test. Whether $\sup\{b_0(E):\mathrm{por}(E)\ge p\}$ is $\asymp p^{-2}$ is left open here.

**4.3 Constants.** The constants are not optimized. In Theorem B the bound $a_\ell\ge\pi2^{-k}$ wastes roughly a
factor 2: numerically the true $\Sigma_{\rho_M}/M$ is about $0.55\,\delta^2\sigma/(2\pi)$ for $\delta\le0.3$. The numerics also
suggest that $\mathrm{por}(F_\delta)=\delta/6$ exactly.

### 5. Numerical sanity checks (not used in the proofs)

These were run with throwaway scripts outside the project tree.

* **Exact rational porosity of truncations of $E_\delta$** (a truncation is a subset, so it can only raise
  porosity). For $\delta=\frac12,\frac3{10},\frac1{10},\frac1{20}$ the result is $\delta/(2(1+\delta))$ exactly (for example $1/22$ for
  $\delta=1/10$), attained at $\{|\theta|\le\pi(1-\delta^2)\}$.
* **Truncations of $F_\delta$** ($\delta=0.5,0.3,0.2,0.1,0.05$). The computed porosity is exactly $\delta/6$.
* **Stress tests against the true sets.** About $3\cdot10^5$ random and adversarial arcs or intervals were tested,
  counting only violations that holes deeper than the enumeration cannot explain. There were no violations of (C3)
  or of $\mathrm{por}(F_\delta)\ge\delta/(6+2\delta)$. The worst observed ratios were $0.2522$ for (C3) at $\delta=\frac12$ (claimed
  $0.25$) and $\approx\delta/6$ for $F_\delta$.
* **The ratio $N/D$ of Proposition 3.** This was computed exactly via the antiderivative $\log\Delta_r$, with
  $\rho$-stable formulas. It always exceeds the analytic bound, and $\varepsilon_{\rm out}\le\Sigma_\rho$ held in every case. For
  example, $F_{0.1}$ with $M=450$ gives $N/D=111.2>100=\delta^{-2}$ (with $1/\mathrm{por}\approx60$, $\log(1/\mathrm{por})\approx4.1$). $E_{0.05}$ with
  $K=3000$ gives $N/D=39.4$ (with $1/\mathrm{por}=42$).
* **Lemma 2.** Over 3000 random $(r,a,b)$, the ratio (gap error)/(Lemma 2 bound) stayed $\le1$, with maximum $0.99999$.

---

## Comparison and rating

I read `CONSTRUCTOR.md` only after the section above was saved.

### Ratings

| Item in CONSTRUCTOR.md | Rating | Comment |
|---|---|---|
| **The claim** (ABGHV's $b_0\asymp\log(1/\mathrm{por})$ is false; $b_0\ge c\,\mathrm{por}^{-1}$ and even $\ge c\,\mathrm{por}^{-2}$ with $\mathrm{por}\to0$) | **VALID** | Reproduced independently with the same mechanism. |
| **Theorem A** (grids $E^{(N)}$: $\frac1{8N}\le\mathrm{por}\le\frac1{4N+2}$, $b\ge4N\log2$, hence $b\ge\frac{\log2}2\mathrm{por}^{-1}$) | **VALID** | Different set from mine, same mechanism. |
| **Theorem B** (Cantor blocks $E_1(C_\delta)$: $\frac{\delta(1-\delta)}{10}\le\mathrm{por}\le\frac\delta6$, $b\ge\frac{(1+2\delta-\delta^2)\log2}{\delta^2}$, hence $b\ge\frac{\log2}{400}\mathrm{por}^{-2}$) | **VALID** | Same set as my $F_\delta$ up to scale; my constants are sharper. |
| **Theorem D** ($E^\sharp_n\supset\mathcal E_n$ with $\mathrm{por}=\frac1n$ exactly and $b\ge\frac{\log2}{400}n^2$) | **VALID** | Not part of my reconstruction; checked line by line. |
| **Theorem E** (roots of unity: $\frac2\pi(\log n-\log\log n)-1.8\le b_k(\mathcal E_n)\le\frac2\pi\log n+2.39$) | **VALID** | Lower bound for $k=0,1,2$; upper bound proved for $b_2$, transferred to $b_0,b_1$ via ABGHV (3). Not in my reconstruction; checked line by line. |

**Steps I think are wrong: none.** I found no error in any load-bearing step. The remarks below are about
constants and presentation only.

### What I checked in CONSTRUCTOR.md

* **Lemma 1** (its own proof of the lower-bound half of ABGHV's duality).
  * Step 1: the datum $(w|E,w'|E,0)$ has norm $\le1$.
  * Step 2: $\int s\,w'=\sum_\ell s_\ell\,\Delta_\ell w=\int s\,D_\tau u$, because $u=w$ on $E$ and the gap endpoints lie in $E$.
  * Step 3: $\int k\chi=\int h\psi$, via Lemma 2.3 (mean value property plus (H)) and Lemma 2.5 ($\Phi=zG'=D_nu-iD_\tau u$).
    The signs are correct.
  * Step 4: Lemma 2.2 (the $L^1$ distance to constants as a supremum over mean-zero $g$ with $|g|\le1$). The median
    construction and the Fejér smoothing are correct.

  This is a sound, self-contained substitute for ABGHV (5). It does not need $1\in E$.
* **Proposition 4.1 and Corollary 4.2.** $H_\alpha=\pi i\frac{1+z}{1-z}G_\alpha$ is ABGHV's $H$ from Sublemma 1, since
  $-2\pi i(\frac12-\frac1{1-z})=\pi i\frac{1+z}{1-z}$. I checked the boundary values $h_\alpha$, $k_\alpha=\cot\frac t2\mathbf 1_{\alpha<|t|\le\pi}$, the identities
  $h_\alpha\ge0$ and $\int h_\alpha=2(\pi-\alpha)$, and the domination used to get (H).
* **Theorem 6.2.**
  * The gaps in $(\gamma,\beta)$ are exactly the scaled pattern gaps.
  * $\|s\|_1=\|k\|_1$, because $s$ is the gap average and $k$ has constant sign on each gap.
  * The per-gap error $(b-a)^2/(\rho_j^2ab)$ holds, by the half-range bound and $\operatorname{osc}\cot$.
  * $\sum_j\rho_j^{-2}\le J+\frac16$.
  * For (6.2): the linear-interpolant bound (Lemma 5.1(b)), $k''\le\frac12\sin^{-3}$, and $(x/\sin x)^3\le1+x^2$ all hold.
* **Porosity.**
  * Lemma 6.3: the dichotomy "full block versus two adjacent blocks", and the $B_0$ case where $(1,2)$ is free.
  * Theorem 6.4: the free arcs $\{1<|\theta|<2\}$.
  * $\varpi(P_N)\ge\min(\frac1N,\frac12)$.
  * Lemma 8.1: the cases (1), (2a), (2b), (2c) and the final minimum.
  * The two extremal arcs $\{|\theta|\le\frac12+\frac1{4N}\}$ and $\{|\theta|\le\frac34\}$. The second is exactly my arc $\{|\theta|\le3u_k\}$.
* **Pattern constants.** $\Theta(P_N)=\frac1{2N}$ (telescoping), $\Theta_3(P_N)\le\frac3{8N^2}+\frac1{N^3}$, and
  $\Theta(C_\delta)\le\delta^2\sigma(\delta)$, which is the same sum as my (C1).
* **Theorem D.** The case analysis (i)–(iii) for $\mathrm{por}(\mathcal E_n\cup E_{\pi/n}(P))=\frac1n$ is correct. That includes the
  sub-cases $v\ge\frac{2\pi}n$ and $I\subset(-2r,2r)$ via Lemma 6.3(c), and the parameter choices $c_*(C_{20/n})\ge\frac2n$ and
  $c_*(P_{\lfloor n/8\rfloor})\ge\frac2n$. Corollary 10.4 then follows, because $\mathrm{por}(E^\sharp_n)=\mathrm{por}(\mathcal E_n)$ exactly.
* **Theorem E(a).** This is the same Poisson test as my Proposition 3, with the better choice $1-r=\log n/n$.
  * $\|k\|_1=\frac2\pi\log\frac{1+r}{1-r}$.
  * The odd-$n$ correction at $\pi$ is at most $2\pi/n^2$.
  * $\|s-k\|_1\le\frac\pi n\mathrm{TV}(k)\le2.42/\log n$.
  * The constant $-1.8$ is correct for odd $n\ge5$ (the subtracted total is $1.792$), and $-1.55$ for even $n$.
* **Theorem E(b).** This is a primal construction.
  * The tent interpolant $g$ satisfies $\int_{\theta_m}^{\theta_{m+1}}g=f_{m+1}-f_m$ and $|g|\le2$.
  * Fourier decay $O(k^{-2})$ gives $\nabla u\in C(\overline{\mathbb D})$ and $D_nu=\tilde g$.
  * The near terms satisfy $2(\mathcal H\Lambda(\frac1{\sqrt2})+\mathcal H\Lambda(1)+\mathcal H\Lambda(2))<2.338$.
  * The far terms are at most $\frac2\pi(1+\log\frac1{\sin(\pi/n)})$, and the arithmetic gives $2.3818\le2.39$.
* **Beyond the claim.** Proposition C, Proposition 1.1 ($\gamma_{\mathcal H_1}=b_0$), and Lemma 10.2
  ($\gamma_{\mathcal H_1}\le\sqrt2\gamma_{A^1}$, under the norm convention stated in its §1.4) are correct as written. I did
  not verify the Vymenets norm conventions against his paper.

### Agreements and discrepancies with my reconstruction

1. **Mechanism: identical.** Both take a test pair whose conjugate part behaves like $\cot\frac t2$ near an accumulation
   point, on a set that is scale invariant around it. The step-approximation error per dyadic scale is $\asymp\mathrm{por}$
   (grids or geometric sequences) or $\asymp\mathrm{por}^2$ (Cantor-filled blocks). The gain per scale is $\frac2\pi\log2$
   (normalized measure), equivalently $4\log2$ in $dt$.
2. **Test function.**
   * CONSTRUCTOR uses the truncated pair $F_{\gamma,\beta}$ from ABGHV Sublemma 1, with $\|h\|_1<4\pi$, and gap averages.
     Then $\|s\|_1=\|k\|_1$ exactly, at the price of the half-range error bound.
   * I use the Poisson kernel $P_r$ ($\|h\|=1$) and gap-midpoint values. That gives half the error bound, at the price
     of a "$-1$" in the limit.
   * Both are correct. My per-scale error bound is half of CONSTRUCTOR's (6.1) bound, which is why my Theorem B
     constant is twice theirs. Their refined (6.2) recovers the same factor for grids.
3. **Duality.** I used ABGHV's (5) as a black box (R2), which needs $E\in S_0$, $|E|=0$, $1\in E$. CONSTRUCTOR reproves
   the needed half from the primal definitions (Lemma 1), which is more robust. There is no conflict: (D) is exactly
   their (3.1) with $\mathrm{Im}\,F(0)=0$.
4. **Theorem A.** The sets differ: dyadic blocks with $N+1$ equally spaced points versus my geometric sequence
   $e^{\pm i\pi(1-\delta)^k}$.
   * For my set, the porosity $\frac\delta{2(1+\delta)}$ is proved exactly. CONSTRUCTOR's exact value $\frac1{4N+2}$ is only NUMERICAL;
     its proved lower bound is $\frac1{8N}$.
   * Resulting constants: mine is $b\ge(2-o(1))\,\mathrm{por}^{-1}$; theirs is $\frac{\log2}2\mathrm{por}^{-1}$ proved, and $\approx\log2\cdot\mathrm{por}^{-1}$ if the
     numerical exact porosity is used.
5. **Theorem B.** Same construction: their $E_1(C_\delta)$ is my $F_\delta$ with the blocks placed in $|\theta|\le1$ instead of
   $|\theta|\le\pi$.
   * Upper porosity bound: both $\delta/6$, from the same extremal arc.
   * Lower porosity bound: mine is $\frac{\delta}{6+2\delta}$, from the sharp Cantor Lemma 4 (C2)/(C3) with constants $\frac\delta{1+\delta}$ and
     $\frac\delta{1+2\delta}$. Theirs is $\frac{\delta(1-\delta)}{10}$, a cruder but correct Lemma 8.1.
   * $b$ bound: mine is $\frac{2\log2(1+2\delta-\delta^2)}{\delta^2}-1$; theirs is $\frac{(1+2\delta-\delta^2)\log2}{\delta^2}$.
   * Final constant in $b\ge c\,\mathrm{por}^{-2}$: mine is $c=0.035$ for $\delta\le\frac1{10}$, tending to $\frac{\log2}{18}$. Theirs is
     $c=\frac{(1-\delta)^2\log2}{100}$, stated as $\ge\frac{\log2}{400}$ for $\delta\le\frac12$, and tending to $\frac{\log2}{100}$. This is not an error,
     only weaker constants. Their numerical "exact $\mathrm{por}=\delta/6$" agrees with my numerics.
6. **Not in my reconstruction.**
   * Theorem D, the exact-porosity strengthening, is a genuinely stronger negative answer to ABGHV 0.3.2: no $\psi\asymp\Psi$
     can exist, with no regularity assumption on $\psi$ or $\Psi$.
   * Theorem E: my Proposition 3 recovers only $b_0(\mathcal E_n)\ge0.34\log n-1$.
   * I also had nothing on Vymenets' $\gamma_{A^1}$ (Corollary 10.3).
7. **Minor notes, not errors.**
   * Theorem E(a): the margin of the constant $-1.8$ at $n=5$ is thin ($1.792$).
   * Theorem B(iii): the constant $\frac{\log2}{400}$ could be improved. A sharper Cantor lemma, as in my Lemma 4 (which
     transfers to their scaling $r=1$), combined with their (6.2) or with my gap-midpoint error bound, gives a constant of
     about $\frac{\log2}{18}$. That is a factor of about 20 over $\frac{\log2}{400}$, and about 5.5 over their asymptotic
     $\frac{\log2}{100}$.
   * The ledger correctly tags as NUMERICAL the exact porosities $\frac1{4N+2}$ and $\frac\delta6$ and the $\approx3/\delta^2$ certificate.
