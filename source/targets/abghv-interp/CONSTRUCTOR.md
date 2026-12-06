# abghv-interp — CONSTRUCTOR (first pass): the ABGHV conjecture $b_0(E)\lesssim\log(1/\operatorname{por}E)$ is false

Role: CONSTRUCTOR, project BOURGAIN72. Written Sat 2026-12-05 (PT).
Read before writing: `NOTE.md`, `STATUS.md`, the ABGHV scan pages pp. 530–550 (`/agent/work/abghv/pg-03..23.png`),
Vymenets pp. 130–133, 141, 146 (`vym-08..11.png`, `vymp-19.png`, text layer). `KILLER*` not read.
Scripts (numerical sanity checks only, never used in a proof): `code/constructor/check_pair.py`,
`code/constructor/certificate_check.py`, `code/constructor/roots_check.py`.

**Tags.** **PROVED** = complete proof in this file (still subject to hostile audit and blind reconstruction per
PROTOCOL). **CITED** = published theorem, location given. **NUMERICAL** = computation, evidence only.
**FAILED** / **CONJECTURE** as usual.

**Convention.** "$b(E)$" stands for any one of $b_0(E),\ b_1(E),\ b_2(E),\ \gamma_{\mathcal H_1}(E)$ (definitions in §1).
Every *lower* bound below holds for each of the four, with the same constant. $\log$ is the natural logarithm.
All $L^1$ norms are with respect to $dt$ on $(-\pi,\pi]$. Every inequality we use is a ratio of two $L^1$ norms, so
nothing changes if $dt$ is replaced by ABGHV's normalized measure $dm=dt/2\pi$.

---------------------------------------------------------------------------------------------------------------

## 0. Results

Points of $\mathbb T$ are written $e^{i\theta}$, $\theta\in(-\pi,\pi]$. For a closed $P\subset[1,2]$ and $0<r\le1$ put
$E_r(P):=\{1\}\cup\{e^{\pm i r2^{-j}t}:\ j\ge1,\ t\in P\}$ (dyadic blocks filled with copies of $P$; §6).

**Theorem A (geometric grids)** [PROVED]. Let $E^{(N)}:=\{1\}\cup\{e^{\pm i2^{-j}(1+k/N)}:\ j\ge1,\ 0\le k\le N\}$, $N\ge1$. Then
$$\frac1{8N}\ \le\ \operatorname{por}(E^{(N)})\ \le\ \frac1{4N+2},\qquad
b(E^{(N)})\ \ge\ 4\log2\cdot N,\qquad b(E^{(N)})\ \ge\ \frac{8\log2\cdot N}{1+\frac3{2N}+\frac4{N^2}} .$$
Hence $b(E^{(N)})\ge\frac{\log2}{2}\operatorname{por}(E^{(N)})^{-1}$ and
$b(E^{(N)})/\log(1/\operatorname{por}E^{(N)})\ \ge\ 4N\log2/\log(8N)\ \to\infty$.

**Theorem B (Cantor-filled blocks)** [PROVED]. Let $C_\delta\subset[1,2]$ be the middle-$\delta$ Cantor set ($0<\delta<1$) and
$E_\delta:=E_1(C_\delta)$. Then
$$\frac{\delta(1-\delta)}{10}\ \le\ \operatorname{por}(E_\delta)\ \le\ \frac\delta6,\qquad
b(E_\delta)\ \ge\ \frac{(1+2\delta-\delta^2)\log2}{\delta^2}\ \ge\ \frac{\log 2}{\delta^2}.$$
Hence $b(E_\delta)\ge\frac{(1-\delta)^2\log2}{100}\operatorname{por}(E_\delta)^{-2}\ge\frac{\log2}{400}\operatorname{por}(E_\delta)^{-2}$ for $\delta\le\frac12$.

**Proposition C (multi-scale lower bound)** [PROVED]. If $E$ is closed, $|E|=0$, and $e^{i(\varphi_0\pm\gamma)},e^{i(\varphi_0\pm\beta)}\in E$ with
$0<\gamma<\beta\le1$, then with $L=\log(\beta/\gamma)$ and the gap energy $Q=\sum\sigma_\ell^2/(a_\ell b_\ell)$ (§9),
$$b(E)\ \ge\ \frac{4L-0.17-1.088\,Q}{4\pi+1.088\,Q},\qquad\text{so } b(E)\ge 0.2\min(L,L/Q)\ \text{ if } L\ge1,\ Q\le L .$$
If $E$ is symmetric about the line through $e^{i\varphi_0}$, the numerator improves to $4L-0.17$.

**Consequences** (§10).
1. [PROVED; the CITED inclusion $\mathrm{Por}\subset S_0$ is used only to place the sets in the scope of the
   conjecture] The ABGHV conjecture $b_0(E)\asymp\log(1/\operatorname{por}E)$ (ABGHV §1.5.1, §3.4) and Vymenets'
   conjecture $\gamma_{\mathcal H_1}(E)\le C\log(1/\operatorname{por}E)$ are **false**. Quantitatively,
   $M(\delta):=\sup\{b_0(E):\operatorname{por}E\ge\delta\}\ \ge\ \frac{\log2}{400}\,\delta^{-2}$ for $0<\delta\le1/40$.
2. [PROVED] $\gamma_{\mathcal H_1}(E)\le\sqrt2\,\gamma_{A^1}(E)$ whenever $|E|=0$. Hence Vymenets' conjecture
   $\gamma_{A^1}(E)\le C/\operatorname{por}E$ is **false**: $\gamma_{A^1}(E_\delta)\operatorname{por}(E_\delta)\ge\frac{\log 2}{10\sqrt2}\frac{1-\delta}\delta\to\infty$.
3. **Theorem D** [PROVED]. For $n\ge40$ there is a closed $E^\sharp_n\supset\mathcal E_n$ ($n$-th roots of unity) with
   $\operatorname{por}(E^\sharp_n)=\frac1n=\operatorname{por}(\mathcal E_n)$ exactly and $b(E^\sharp_n)\ge\frac{\log2}{400}n^2$, while
   $b_2(\mathcal E_n)\le\frac2\pi\log n+2.39$ (Theorem E). **ABGHV §0.3.2 has a negative answer, in the strongest sense:**
   for *arbitrary* functions $\psi,\Psi$ with $\psi(\operatorname{por}E)\le b_k(E)\le\Psi(\operatorname{por}E)$ for all porous
   $E$ of small porosity, $\Psi(1/n)/\psi(1/n)\ge c\,n^2/\log n$. No regularity of $\psi,\Psi$ is assumed. This is
   PROVED for $k=2$; for $k=0,1$ it uses the CITED equality $b_0=b_1=b_2$ (ABGHV (3)).

**Theorem E (roots of unity, sharp constant)** [lower bound PROVED; upper bound PROVED for $b_2$; transfer to
$b_0,b_1$ CITED (ABGHV (3))]. For $n\ge8$:
$$\tfrac2\pi(\log n-\log\log n)-1.8\ \le\ b_k(\mathcal E_n)\ \le\ \tfrac2\pi\log n+2.39,\qquad
\lim_{n\to\infty}\frac{b_k(\mathcal E_n)}{\log n}=\frac2\pi\quad(k=0,1,2).$$
(The order $\log n$ is Vymenets' Theorem 2 [CITED]; the constant $2/\pi$ is, to our knowledge, new.)

**Mechanism.** Porosity controls the gaps one scale at a time. The conjugate function, however, sums contributions
from all scales: a set can carry infinitely many dyadic scales, each with small relative gap energy $\eta$. Then
the test pair of §4 gains $\log 2$ per scale and loses only $\eta$ per scale, so $b\gtrsim1/\eta$. This gives
$\eta\asymp1/N\asymp\operatorname{por}$ for grids and $\eta\asymp\delta^2\asymp\operatorname{por}^2$ for Cantor-filled blocks.

---------------------------------------------------------------------------------------------------------------

## 1. Definitions, exactly as in ABGHV and Vymenets

ABGHV = A. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, GAFA 5 (1995) 529–571.
[Vy] = Yu. Ya. Vymenets, Algebra i Analiz 7:4 (1995) 123–156 (= St. Petersburg Math. J. 7 (1996) 595–618).

**1.1 Arcs, measure, porosity.** $m$ is normalized Lebesgue measure on $\mathbb T$ and $|A|=m(A)$ (ABGHV p. 546,
footnote). We write lengths in $dt$, and only ratios occur. ABGHV p. 530: *"E is porous if there is a positive c
such that any arc $I\subset\mathbb T$ contains a subarc J free of E and satisfying $m(J)\ge cm(I)$; the maximal of such c,
por(E), is called the porosity of E"*. [Vy] p. 132 gives the equivalent formula: for arcs $I$ (*"компактной или
открытой"*, compact or open), $\operatorname{por}_IE=\frac1{|I|}\max\{|J|: J\text{ a subarc of }I,\ J\cap E=\varnothing\}$ and
$\operatorname{por}E=\inf_{I\subset\mathbb T}\operatorname{por}_IE$. So
$$\operatorname{por}(E)=\inf_I\rho_E(I),\qquad \rho_E(I):=\frac{\sup\{|J|:\ J\subset I\text{ an open arc},\ J\cap E=\varnothing\}}{|I|}. \tag{1.1}$$
*Conventions do not matter.* Whether $I$ and $J$ are open or closed changes neither $\rho_E(I)$ nor the infimum: an
open free subarc of $\bar I$ lies in $\operatorname{int}I$, and closed free arcs are exhausted by open ones. Admitting $I=\mathbb T$
does not change the infimum either. Indeed, $\rho_E(\mathbb T)$ is the largest gap divided by $2\pi$, and this is the limit
of $\rho_E(I_\varepsilon)$, where $I_\varepsilon$ is $\mathbb T$ minus an open arc of length $\varepsilon$ centred at a point of $E$. The supremum in
(1.1) is attained when positive (only finitely many components of $I\setminus E$ are longer than any given
$\varepsilon>0$), so "maximal $c$" equals the infimum (1.1).

**1.2 Spaces and norms.** $D_\tau u(\zeta)=\frac{du(e^{i\theta})}{d\theta}\big|_{\theta=\theta_0}$ and $D_nu(\zeta)=\frac{du(r\zeta)}{dr}\big|_{r=1}$, with $\zeta=e^{i\theta_0}$
(ABGHV (7), (8), p. 534).
- ABGHV (9): $\|f\|_{C^1(\mathbb T)}:=\max(|f(1)|,\|D_\tau f\|_{C(\mathbb T)})$, where $\|\varphi\|_{C(\mathbb T)}=\max_{\mathbb T}|\varphi|$. All spaces are real.
- $\mathcal H^1$ is the space of harmonic functions in $\mathbb D$ that are $C^1$ up to $\mathbb T$. In [Vy] p. 131:
  $\mathcal H_1=\{u\in C^1(\mathbb D\cup\mathbb T):\Delta u=0\text{ в }\mathbb D\}$, i.e. $\nabla u$ extends continuously to $\bar{\mathbb D}$.
  ABGHV (10): $\|u\|_{\mathcal H^1}:=\max(|u(1)|,\|D_\tau u\|_{C(\mathbb T)},\|D_nu\|_{C(\mathbb T)})$.
- $C^1(E):=C^1(\mathbb T)|E$ (ABGHV 0.3.1), with the quotient norm
  $\|\varphi\|_{C^1(E)}=\inf\{\|F\|_{C^1(\mathbb T)}:F\in C^1(\mathbb T),\ F|E=\varphi\}$ (ABGHV 1.4.2–1.4.3). The scan of 1.4.2 reads
  "factor norm of $C^0(\mathbb T)/\operatorname{Ker}R_E$"; the proof of 1.4.3(b) ("taking infimum over all $F\in C^1$ agreeing with
  $\varphi$ on $E$") shows that $C^1(\mathbb T)/\operatorname{Ker}R_E$ is meant.
- $\operatorname{Jet}(E)=\{(f|E,(D_\tau f)|E):f\in C^1(\mathbb T)\}$ with $\|x\|_{\rm Jet}=\inf\{\|f\|_{C^1}:x=(f|E,(D_\tau f)|E)\}$ (ABGHV 0.3.1, 1.4.4).
  Products carry the max-norm (ABGHV 1.3.1: *"we usually assume that Π is endowed with the $\|\ \|_\infty$-norm"*).
- ABGHV 0.3.1: $\tau_0:u\mapsto(u|E,D_\tau u|E,D_nu|E)$ from $\mathcal H^1$ to $\operatorname{Jet}(E)\times C(E)$; $\tau_1:u\mapsto u|E$ from
  $\mathcal H^1_{0,n}=\{u\in\mathcal H^1:D_nu|E=0\}$ to $C^1(E)$; $\tau_2:u\mapsto u|E$ from $\mathcal H^1$ to $C^1(E)$. $E\in S_k$ iff $\tau_k$ is onto.
- ABGHV 0.3.2: $b_k(E):=\|(\dot\tau_k(E))^{-1}\|$, where $\dot\tau_k$ is the factored operator. Equivalently
  $b_k(E)=\sup_{y\ne0}\inf\{\|u\|:\tau_ku=y\}/\|y\|$, i.e. *"$b_2(E)$ is the infimum of all numbers $c>0$ such that for
  any $f\in C^1(E)$ there is a $u\in\mathcal H^1$ satisfying $u|E=f$, $\|u\|_{\mathcal H^1}\le c\|f\|_{C^1(E)}$"*. We put $b_k(E)=+\infty$
  if $E\notin S_k$; lower bounds are then trivial.

**1.3 Conjugate function, classes, Step.**
- ABGHV (5), p. 532: $\tilde f(e^{i\theta}):=\mathrm{p.v.}\frac1{2\pi}\int_{-\pi}^{\pi}f(e^{i\tau})\cot\frac{\theta-\tau}2\,d\tau$.
- Disc algebra $A:=\{\phi\in C(\mathbb D\cup\mathbb T):\phi|\mathbb D\text{ complex analytic}\}$ and $A^1:=\{f\in A:f'\in A\}$ (ABGHV p. 530).
- $\mathcal A:=\{f\in C(\mathbb T):\int f\,dm=0,\ \tilde f\in C(\mathbb T)\}$, *"in other words, $f=\operatorname{Re}g|\mathbb T$ where $g\in A$, $g(0)=0$; in that case
  $\tilde f=\operatorname{Im}g|\mathbb T$"* (ABGHV 0.4). The harmonic conjugate is normalized by $\tilde u(0)=0$ ([Vy] p. 132).
- ABGHV 2.3.1, p. 542: *"We denote by Step the set of all real functions $f\in L^1(m)$ which coincide with a constant on
  every $\ell\in\mathcal L$ and vanish on E"*. Here $\mathcal L=\mathcal L(E)$ is the set of open arcs complementary to $E$.
- ABGHV (5), p. 544: *"there exists a $c>0$ such that for any $s\in$ Step
  $c\inf_{h\in H^1,c'\in\mathbb R}\big(\int|h|+\int|s-\tilde h-c'|\big)\ge\inf_{c'\in\mathbb R}\int|s-c'|$"*. Here $H^1$ is the real Hardy space
  ($h\in L^1$, $\tilde h\in L^1$, p. 542), and *"the least possible constants c in (4) and (5) coincide. Recall that the
  first constant is $b_0(E)$."* We do **not** use this duality; Lemma 1 below proves the half we need from scratch.

**1.4 Vymenets' constants** ([Vy] pp. 132–133, verbatim up to typography):
$\gamma_{\mathcal H_1}(E)=\inf\{\gamma>0:\forall f_1\in C^1(\mathbb T)\ \forall f_2\in C(\mathbb T)\ \exists u\in\mathcal H_1:\ u|_E=f_1|_E,\ \frac{du}{d\tau}|_E=\frac{df_1}{d\tau}|_E,\ \frac{du}{dn}|_E=f_2|_E,\ \|u\|_{\mathcal H_1}\le\gamma\max(\|f_1\|_{C^1(\mathbb T)},\|f_2\|_{C(\mathbb T)})\}$;
$\gamma_{A^1}(E)=\inf\{\gamma>0:\forall F\in C^1_{\mathbb C}(\mathbb T)\ \exists G\in A^1:\ G|_E=F|_E,\ \frac{dG}{d\tau}|_E=\frac{dF}{d\tau}|_E,\ \|G\|_{A^1}\le\gamma\|F\|_{C^1_{\mathbb C}(\mathbb T)}\}$,
with $\|u\|_{\mathcal H_1}=\max(|u(1)|,\|\frac{du}{dn}\|_{C(\mathbb T)},\|\frac{du}{d\tau}\|_{C(\mathbb T)})$ (p. 130) and
$\|G\|_{A^1}=\max(|G(1)|,\|\frac{dG}{d\tau}\|_{C_{\mathbb C}(\mathbb T)})$ (p. 146, displayed in the proof of Theorem 3). We read
$\|F\|_{C^1_{\mathbb C}(\mathbb T)}=\max(|F(1)|,\|\frac{dF}{d\tau}\|_{C_{\mathbb C}(\mathbb T)})$, the complex analogue of (9); [Vy] uses it this way on p. 146. Any other
choice changes only the constant $\sqrt2$ in Lemma 10.2.

**Proposition 1.1** [PROVED]. $\gamma_{\mathcal H_1}(E)=b_0(E)$ for every closed $E$.
*Proof.* A datum $y\in\operatorname{Jet}(E)\times C(E)$ has representations $y=(f_1|E,f_1'|E,f_2|E)$. Since the two
coordinates are independent, $\inf_{(f_1,f_2)}\max(\|f_1\|_{C^1},\|f_2\|_C)=\max(\|(f_1|E,f_1'|E)\|_{\rm Jet},\|f_2|E\|_{C(E)})=\|y\|$. The $f_2$-part
of the infimum is attained by a norm-preserving Tietze extension. If $\gamma>b_0$, every representation admits $u$
with $\tau_0u=y$ and $\|u\|\le\gamma\|y\|\le\gamma\max(\dots)$, so $\gamma_{\mathcal H_1}\le b_0$. If $\gamma<b_0$, pick $y$ with
$\inf\{\|u\|:\tau_0u=y\}>\gamma\|y\|$ and then a representation with $\gamma\max(\dots)$ still below that infimum; so
$\gamma_{\mathcal H_1}\ge b_0$. ∎

**1.5 Results we cite** (used only where stated).
- [C1] ABGHV Theorem 1 (§0.6; $\mathrm{Por}\subset S_0$ is the Corollary in §1.5, via Bruna's theorem): $S_0=S_1=S_2=\mathrm{Por}$.
  In particular every porous $E$ has $b_k(E)<\infty$ and lies in the scope of the conjecture.
- [C2] ABGHV (3), §0.3.2, proved in §2.5.3 and §2.5.5: $b_0(E)=b_1(E)=b_2(E)$ for $E\in S_0$. Used only in Theorem E
  and Corollary 10.4, for $k=0,1$.
- [C3] [Vy] Theorem 2, p. 141: $C_1\log(n+1)\le\gamma_{\mathcal H_1}(\mathcal E_n)\le C_2\log(n+1)$. An alternative to Theorem E(b) for
  $k=0$.
- [C4] Standard Hardy-space facts, used only in remarks: (a) if $F\in H^1(\mathbb D)$ then $F_r\to F^*$ in $L^1$ (Duren,
  *Theory of $H^p$ spaces*, Thm 2.6); (b) if $h,\tilde h\in L^1$ then $P[h]+iQ[h]\in H^1$ with boundary values $h+i\tilde h$ a.e.
  (classical; e.g. Zygmund, *Trigonometric Series* I, Ch. VII; Garnett, *Bounded Analytic Functions*, Ch. III).

---------------------------------------------------------------------------------------------------------------

## 2. Elementary lemmas

**Lemma 2.1 (porous sets are null)** [PROVED]. If $E$ is closed and $\operatorname{por}(E)>0$, then $|E|=0$.
*Proof.* Let $c=\operatorname{por}E$. If $|E|>0$, the Lebesgue density theorem gives $x\in E$ with
$|E\cap I_\varepsilon|/|I_\varepsilon|\to1$, where $I_\varepsilon$ is the closed arc of length $2\varepsilon$ centred at $x$. But $I_\varepsilon$ contains an open arc
disjoint from $E$ of length $\ge c|I_\varepsilon|$, so $|E\cap I_\varepsilon|\le(1-c)|I_\varepsilon|$, a contradiction. ∎

**Lemma 2.2 ($L^1$ distance to constants)** [PROVED]. For real $s\in L^1(\mathbb T)$,
$$\sup\Big\{\int s\,g\,dt:\ g\in C(\mathbb T)\text{ real},\ \int g\,dt=0,\ \|g\|_\infty\le1\Big\}=\min_{c\in\mathbb R}\|s-c\|_1 .$$
*Proof.* "$\le$": $\int sg=\int(s-c)g\le\|s-c\|_1$. "$\ge$": let $c:=\inf\{c':|\{s>c'\}|\le\pi\}$. By monotone limits,
$|\{s>c\}|\le\pi$ and $|\{s<c\}|\le\pi$. Hence $\big||\{s>c\}|-|\{s<c\}|\big|\le|\{s=c\}|$, and there is $\kappa\in[-1,1]$ such that
$g_0:=\mathbf 1_{\{s>c\}}-\mathbf 1_{\{s<c\}}+\kappa\mathbf 1_{\{s=c\}}$ has $\int g_0=0$. Then $\int sg_0=\int(s-c)g_0=\|s-c\|_1$. Let $g_k:=g_0*K_k$ with $K_k$
the Fejér kernels. Each $g_k$ is continuous with $|g_k|\le1$ and $\int g_k=0$, and $g_k\to g_0$ a.e., so $\int sg_k\to\int sg_0$ by
dominated convergence. The minimum over $c$ exists because $c\mapsto\|s-c\|_1$ is continuous and coercive. ∎

**Hypothesis (H)** on an analytic $F$ in $\mathbb D$: radial limits $F^*(e^{it})$ exist a.e., and $\int_{\mathbb T}|F(re^{it})-F^*(e^{it})|\,dt\to0$
as $r\uparrow1$. (H) holds for every $F\in H^1(\mathbb D)$ by [C4a]. By dominated convergence it also holds whenever
$F(re^{it})\to F^*(e^{it})$ a.e. and $\sup_{r<1}|F(re^{it})|\le M(t)$ for some $M\in L^1$; this is how we verify it for all explicit $F$
below, so [C4a] is never needed.

**Lemma 2.3 (pairing)** [PROVED]. Let $F$ satisfy (H), and let $\Phi\in A$ with $\Phi(0)=0$. Then $\int_{\mathbb T}F^*\Phi\,dt=0$. Writing
$F^*=h+ik$ and $\Phi|_{\mathbb T}=\psi+i\chi$ (real $h,k,\psi,\chi$): $\ \int h\psi\,dt=\int k\chi\,dt$.
*Proof.* For $r<1$, $\int F(re^{it})\Phi(re^{it})dt=2\pi F(0)\Phi(0)=0$ (mean value property). Moreover
$\big|\int F^*\Phi-\int F_r\Phi_r\big|\le\|\Phi\|_\infty\|F^*-F_r\|_1+\|F^*\|_1\sup_t|\Phi(e^{it})-\Phi(re^{it})|\to0$, by (H) and the uniform
continuity of $\Phi$ on $\bar{\mathbb D}$. Take real parts. ∎

**Corollary 2.4 (the identity in ABGHV's notation)** [PROVED modulo [C4b]; not used later]. If $h\in L^1(\mathbb T)$ is real
with $\tilde h\in L^1(\mathbb T)$, and $\psi\in\mathcal A$, then $\int\tilde h\,\tilde\psi\,dt=\int h\,\psi\,dt$.
*Proof.* $F:=P[h]+iQ[h]\in H^1$ with $F^*=h+i\tilde h$ a.e. [C4b], so (H) holds [C4a]. $\Phi:=P\psi+iQ\psi\in A$, $\Phi(0)=\int\psi\,dm=0$
and $\Phi|_{\mathbb T}=\psi+i\tilde\psi$ (ABGHV 1.1). Apply Lemma 2.3. ∎

**Lemma 2.5 (structure of $\mathcal H^1$)** [PROVED]. Let $u\in\mathcal H^1$ and put $\psi:=D_nu$, $\chi:=-D_\tau u$. There is $\Phi\in A$ with
$\Phi(0)=0$ and $\Phi|_{\mathbb T}=\psi+i\chi$. (Hence $\int\psi=0$ and $\psi\in\mathcal A$ with $\tilde\psi=-D_\tau u$, as in ABGHV 1.3(b).)
*Proof.* Let $v$ be the harmonic conjugate of $u$ with $v(0)=0$ and $G=u+iv$. Then $G'=u_x-iu_y$ in $\mathbb D$, which extends
continuously to $\bar{\mathbb D}$; put $\Phi(z):=zG'(z)$. Since $\nabla u\in C(\bar{\mathbb D})$, the identities
$u(e^{i\theta_2})-u(e^{i\theta_1})=\int_{\theta_1}^{\theta_2}\nabla u(e^{i\theta})\cdot ie^{i\theta}d\theta$ and $u(\zeta)-u(\rho\zeta)=\int_\rho^1\nabla u(r\zeta)\cdot\zeta\,dr$ (limits of
the same identities inside $\mathbb D$) give $D_\tau u(\zeta)=\nabla u(\zeta)\cdot i\zeta$ and $D_nu(\zeta)=\nabla u(\zeta)\cdot\zeta$. With
$\zeta=\cos\theta+i\sin\theta$,
$\zeta(u_x-iu_y)=(u_x\cos\theta+u_y\sin\theta)+i(u_x\sin\theta-u_y\cos\theta)=D_nu-iD_\tau u$. ∎

---------------------------------------------------------------------------------------------------------------

## 3. Lemma 1: the test-pair lower bound

**Lemma 1** [PROVED]. Let $E\subsetneq\mathbb T$ be closed and nonempty, $s\in\mathrm{Step}(E)$, and let $F$ be analytic in $\mathbb D$, satisfy
(H), and have $F^*=h+ik$. Then, for $b\in\{b_0(E),b_1(E),b_2(E),\gamma_{\mathcal H_1}(E)\}$,
$$\min_{c\in\mathbb R}\|s-c\|_1\ \le\ b\cdot\big(\|h\|_1+\|s-k\|_1\big).\tag{3.1}$$
In particular $b\ge\min_c\|s-c\|_1\,/\,(\|h\|_1+\|s-k\|_1)$ whenever the denominator is positive.

*Proof.* We may assume $b<\infty$. Fix $\varepsilon>0$ and a real $w\in C^1(\mathbb T)$ with $w(1)=0$ and $\|w'\|_\infty\le1$, where $w'=D_\tau w$. Then
$\|w\|_{C^1(\mathbb T)}\le1$.

*Step 1 (an interpolant).* There is $u\in\mathcal H^1$ with $u|E=w|E$ and $\|u\|_{\mathcal H^1}\le b+\varepsilon$:
- for $b_2$, use $\|w|E\|_{C^1(E)}\le\|w\|_{C^1(\mathbb T)}\le1$ (quotient norm) and the definition of $b_2$;
- for $b_1$, the same with $u\in\mathcal H^1_{0,n}$;
- for $b_0$, the datum $y=(w|E,w'|E,0)$ has $\|y\|=\max(\|(w|E,w'|E)\|_{\rm Jet},0)\le\|w\|_{C^1}\le1$, and $\tau_0u=y$ gives $u|E=w|E$;
- for $\gamma_{\mathcal H_1}$, take $f_1=w$, $f_2=0$.

*Step 2 (Step functions see only the increments on $E$).* Each $\ell\in\mathcal L(E)$ is an open arc with endpoints
$a_\ell,b_\ell\in E$ (positive orientation), $\mathbb T\setminus E=\bigsqcup_\ell\ell$, $s=s_\ell$ on $\ell$, and $s=0$ on $E$. Since $w'$ and $D_\tau u$ are
continuous,
$$\int_{\mathbb T}s\,w'\,dt=\sum_\ell s_\ell\,(w(b_\ell)-w(a_\ell))=\sum_\ell s_\ell\,(u(b_\ell)-u(a_\ell))=\int_{\mathbb T}s\,D_\tau u\,dt .$$
The series converges absolutely, since $|s_\ell(w(b_\ell)-w(a_\ell))|\le|s_\ell||\ell|$ and $\sum|s_\ell||\ell|=\|s\|_1$. If $E$ is a single point,
$a_\ell=b_\ell$ and both sides vanish.

*Step 3 (pairing).* Let $\psi=D_nu$ and $\chi=-D_\tau u$. Lemma 2.5 supplies $\Phi$, and Lemma 2.3 gives $\int k\chi=\int h\psi$. Hence
$$\int s\,w'=-\int s\chi=-\int(s-k)\chi-\int h\psi,\qquad
\Big|\int s\,w'\Big|\le\|s-k\|_1\|D_\tau u\|_\infty+\|h\|_1\|D_nu\|_\infty\le(\|s-k\|_1+\|h\|_1)(b+\varepsilon).$$

*Step 4 (duality).* The derivatives of admissible $w$ are exactly the real $g\in C(\mathbb T)$ with $\int g=0$ and $\|g\|_\infty\le1$
(take $w(e^{i\theta}):=\int_0^\theta g$). Taking the supremum over $w$ and using Lemma 2.2 gives
$\min_c\|s-c\|_1\le(\|s-k\|_1+\|h\|_1)(b+\varepsilon)$. Let $\varepsilon\to0$. ∎

**Remarks.** (i) Neither the term $|u(1)|$ of (10) nor $1\in E$ is used. Lemma 1 itself does not need $|E|=0$, but
$|E|=0$ is used below to write $\|s-k\|_1$ as a sum over arcs; it holds for porous $E$ by Lemma 2.1.
(ii) If $\operatorname{Im}F(0)=0$, then $k=\tilde h$ a.e. [C4], and (3.1) is ABGHV (5) with $c=b_0$ and $c'=0$. Lemma 1 is the
elementary half of ABGHV's duality §2.5 (the half giving lower bounds); allowing $\operatorname{Im}F(0)\ne0$ corresponds to $c'$.

---------------------------------------------------------------------------------------------------------------

## 4. The explicit conjugate pair

**Proposition 4.1** [PROVED]. For $0<\alpha<\pi$ let
$$\kappa_\alpha(z)=\frac{z-e^{i\alpha}}{1-e^{i\alpha}z},\quad G_\alpha=\log\kappa_\alpha\ \ (\operatorname{Im}G_\alpha\in(-\pi,0)\text{ on }\mathbb D),\quad
H_\alpha(z)=\pi i\,\frac{1+z}{1-z}\,G_\alpha(z),\quad F_\alpha=H_\alpha/\pi^2 .$$
(i) $F_\alpha$ is analytic in $\mathbb D$ and continuous on $\bar{\mathbb D}\setminus\{e^{\pm i\alpha}\}$, with $F_\alpha(0)=(\pi-\alpha)/\pi$.
(ii) There is $M_\alpha\in L^1(\mathbb T)$ with $|F_\alpha(re^{it})|\le M_\alpha(t)$ for $0\le r<1$; hence $F_\alpha$ satisfies (H), and $F_\alpha\in H^1$.
(iii) For $t\in(-\pi,\pi]\setminus\{0,\pm\alpha\}$: $F_\alpha(e^{it})=h_\alpha(t)+ik_\alpha(t)$, where
$$h_\alpha(t)=-\frac1\pi\cot\frac t2\,\log\Big|\frac{\sin\frac{t-\alpha}2}{\sin\frac{t+\alpha}2}\Big|,\qquad k_\alpha(t)=\cot\frac t2\,\mathbf 1_{\{\alpha<|t|\le\pi\}} .$$
(iv) $h_\alpha$ is even and $h_\alpha\ge0$, so
$$\|h_\alpha\|_{L^1(dt)}=\int_{\mathbb T}h_\alpha\,dt=2\pi\operatorname{Re}F_\alpha(0)=2(\pi-\alpha)<2\pi .\tag{4.1}$$
(v) (not needed) Since $\operatorname{Im}F_\alpha(0)=0$, $k_\alpha=\tilde h_\alpha$ a.e. in the sense of ABGHV (5).

*Proof.* (i) $\kappa_\alpha$ is a Möbius map with $\kappa_\alpha(\mathbb T\setminus\{e^{-i\alpha}\})\subset\mathbb R$ and $\kappa_\alpha(0)=-e^{i\alpha}$, which has $\operatorname{Im}=-\sin\alpha<0$. So
$\kappa_\alpha(\mathbb D)=\{\operatorname{Im}w<0\}$ and $G_\alpha$ is analytic in $\mathbb D$. On $\{\operatorname{Im}w\le0\}\setminus\{0\}$ the branch with $\arg\in[-\pi,0]$ is
continuous, and $\kappa_\alpha$ is continuous on $\bar{\mathbb D}\setminus\{e^{-i\alpha}\}$ and vanishes only at $e^{i\alpha}$. Hence $G_\alpha\in C(\bar{\mathbb D}\setminus\{e^{\pm i\alpha}\})$.
Near $z=1$: $\kappa_\alpha(z)-1=(z-1)(1+e^{i\alpha})/(1-e^{i\alpha}z)$, so $|\kappa_\alpha-1|\le1/2$ on $|z-1|\le2\rho_0$, where
$\rho_0:=|1-e^{i\alpha}|/16$. There $G_\alpha$ coincides with the principal logarithm of $\kappa_\alpha$, which is analytic and
vanishes at $1$. Hence $(1+z)G_\alpha(z)/(1-z)$ has a removable singularity at $1$, and $H_\alpha$ extends analytically to
$\{|z-1|<2\rho_0\}$. Finally $F_\alpha(0)=\frac{i}{\pi}\log(-e^{i\alpha})=\frac i\pi\cdot i(\alpha-\pi)=\frac{\pi-\alpha}\pi$, since $\arg(-e^{i\alpha})=\alpha-\pi\in(-\pi,0)$.

(ii) Let $B_\alpha:=\max\{|H_\alpha(z)|:|z-1|\le\rho_0,\ |z|\le1\}<\infty$. Elsewhere in $\mathbb D$, $|1+z|/|1-z|\le2/\rho_0$, and, because
$|1-e^{i\alpha}z|=|z-e^{-i\alpha}|$,
$|G_\alpha(z)|\le\pi+|\log|z-e^{i\alpha}||+|\log|z-e^{-i\alpha}||$. For $0\le r\le1$, $|re^{i\phi}-1|^2-\sin^2\phi=(\cos\phi-r)^2\ge0$, so
$|\sin\phi|\le|re^{i\phi}-1|\le2$ and $|\log|re^{it}-e^{\pm i\alpha}||\le\log2+|\log|\sin(t\mp\alpha)||$. Thus
$M_\alpha(t):=\pi^{-2}\big[B_\alpha+\frac{2\pi}{\rho_0}(\pi+2\log2+|\log|\sin(t-\alpha)||+|\log|\sin(t+\alpha)||)\big]$ works, and $M_\alpha\in L^1$.
Pointwise convergence $F_\alpha(re^{it})\to F_\alpha(e^{it})$ for $t\ne\pm\alpha$ follows from (i).

(iii) $e^{it}-e^{i\alpha}=2ie^{i(t+\alpha)/2}\sin\frac{t-\alpha}2$ and $1-e^{i(t+\alpha)}=-2ie^{i(t+\alpha)/2}\sin\frac{t+\alpha}2$, so
$\kappa_\alpha(e^{it})=-\sin\frac{t-\alpha}2\big/\sin\frac{t+\alpha}2\in\mathbb R$. This is $>0$ for $|t|<\alpha$ and $<0$ for $\alpha<|t|\le\pi$ (sign check of
the two sines). Hence $G_\alpha(e^{it})=L_\alpha(t)-i\pi\mathbf 1_{\{\alpha<|t|\le\pi\}}$, with $L_\alpha(t)=\log|\sin\frac{t-\alpha}2/\sin\frac{t+\alpha}2|$. Also
$\frac{1+e^{it}}{1-e^{it}}=i\cot\frac t2$, so $H_\alpha(e^{it})=\pi i\cdot i\cot\frac t2\cdot G_\alpha(e^{it})=-\pi\cot\frac t2\,L_\alpha(t)+i\pi^2\cot\frac t2\,\mathbf 1_{\{\alpha<|t|\le\pi\}}$.

(iv) $L_\alpha$ and $\cot\frac t2$ are odd, so $h_\alpha$ is even. For $0<t<\pi$,
$\sin^2\frac{t+\alpha}2-\sin^2\frac{t-\alpha}2=\sin t\sin\alpha>0$, so $L_\alpha(t)<0$ while $\cot\frac t2>0$; hence $h_\alpha\ge0$. By (ii) and dominated
convergence, $\int h_\alpha=\operatorname{Re}\lim_{r\uparrow1}\int F_\alpha(re^{it})dt=2\pi\operatorname{Re}F_\alpha(0)=2(\pi-\alpha)$. (v) follows from [C4]. ∎

**Corollary 4.2 (two-sided truncation)** [PROVED]. For $0<\gamma<\beta\le\pi$ put $F_{\gamma,\beta}:=F_\gamma-F_\beta$ (with $F_\pi:=0$). Then
$F_{\gamma,\beta}$ satisfies (H) and $F^*_{\gamma,\beta}=h_{\gamma,\beta}+ik_{\gamma,\beta}$ a.e., where
$$k_{\gamma,\beta}(t)=\cot\frac t2\,\mathbf 1_{\{\gamma<|t|\le\beta\}},\qquad h_{\gamma,\beta}=h_\gamma-h_\beta,\qquad
\|h_{\gamma,\beta}\|_1\le2(\pi-\gamma)+2(\pi-\beta)<4\pi .\tag{4.2}$$
For $\beta=\pi$: $\|h_{\gamma,\pi}\|_1=2(\pi-\gamma)$.

**Remark 4.3 (relation to ABGHV Sublemma 1, pp. 548–549).** ABGHV use the same analytic function: their
$f_\alpha=\operatorname{Re}H=-\frac\pi2\operatorname{ctg}\frac t2\,\ell(t)$ with $\ell=2L_\alpha$, and $\tilde f_\alpha=\pi^2\operatorname{ctg}\frac t2\,\chi_{\Gamma_\alpha}$, so $f_\alpha=\pi^2h_\alpha$. Their bound
$\int|f_\alpha|dm\le c$ (with $c=2\int_0^\infty y^{-1}\log|\frac{y+1}{y-1}|dy=\pi^2$) is here sharpened to the exact value
$\int|f_\alpha|dm=\pi(\pi-\alpha)$. Our proof of membership in (H) uses the domination (ii) instead of Smirnov's theorem.
NUMERICAL cross-check (`check_pair.py`): the boundary values agree with $H_\alpha(0.999999999e^{it})$ to $10^{-7}$; $\int h_\alpha$
agrees with $2(\pi-\alpha)$ to 15 digits; and $\hat k_\alpha(n)=-i\operatorname{sgn}(n)\hat h_\alpha(n)$ holds to $10^{-6}$ for $1\le|n|\le50$.

---------------------------------------------------------------------------------------------------------------

## 5. Step-error estimates and elementary inequalities

**Lemma 5.1** [PROVED]. Let $\ell=(a,b)$, $\sigma=b-a$, $g$ bounded measurable on $\ell$, and $\bar g=\sigma^{-1}\int_\ell g$.
(a) $\int_\ell|g-\bar g|\le\frac\sigma2(\sup_\ell g-\inf_\ell g)$.
(b) If $g\in C^2[a,b]$: $\int_\ell|g-\bar g|\le\frac\sigma4|g(b)-g(a)|+\frac{\sigma^3}4\max_{[a,b]}|g''|$.
*Proof.* (a) By Cauchy–Schwarz and minimality of the mean in $L^2$, with $\mu=\frac12(\sup g+\inf g)$:
$\int|g-\bar g|\le\sigma^{1/2}(\int|g-\bar g|^2)^{1/2}\le\sigma^{1/2}(\int|g-\mu|^2)^{1/2}\le\frac\sigma2(\sup g-\inf g)$.
(b) Let $\lambda$ be the linear interpolant of $g$ at $a,b$. Then $\|g-\lambda\|_\infty\le\frac{\sigma^2}8\max|g''|$, and
$\int|\lambda-\bar\lambda|=\frac\sigma4|g(b)-g(a)|$ (mean absolute deviation of a uniform distribution). Since
$|g-\bar g|\le|\lambda-\bar\lambda|+|g-\lambda|+|\bar\lambda-\bar g|$, we get $\int|g-\bar g|\le\frac\sigma4|g(b)-g(a)|+2\sigma\|g-\lambda\|_\infty$. ∎

**Lemma 5.2** [PROVED]. Let $k(t)=\cot(t/2)$.
(a) $\cot x-\cot y=\frac{\sin(y-x)}{\sin x\sin y}$; $\ \cot x-\cot2x=\frac1{\sin2x}$; $\ \int_a^b k=2\log\frac{\sin(b/2)}{\sin(a/2)}$.
(b) $\sin x\ge\frac{\sin X}X\,x$ for $0\le x\le X<\pi$ (concavity).
(c) For $0<x\le1$: $\frac x{\sin x}\le1+\frac{x^2}5$, $(\frac x{\sin x})^2\le1+\frac{x^2}2$, $(\frac x{\sin x})^3\le1+x^2$. *(From $\sin x\ge x-x^3/6$:
$x/\sin x\le(1-y)^{-1}\le1+\frac65y$ with $y=x^2/6\le\frac16$. Then expand the powers.)*
(d) $\rho_*:=2\sin\frac12=0.958851\ldots$, $1/\rho_*^2=1.08767\ldots$, $4\log\rho_*>-0.1681$, $4\log(1/\sin\frac12)<2.942$.
(e) On $(0,\pi)$, $k$ is positive and decreasing, and $k''(t)=\frac12\cos\frac t2/\sin^3\frac t2$ is positive and decreasing. For
$0<a<b<\pi$: $\operatorname{osc}_{(a,b)}k=k(a)-k(b)=\frac{\sin((b-a)/2)}{\sin(a/2)\sin(b/2)}$.

---------------------------------------------------------------------------------------------------------------

## 6. Block sets: a general certificate and porosity bounds

**Definition 6.1.** A *pattern* is a closed $P\subset[1,2]$ with $1,2\in P$ and $|P|=0$. Its *gaps* are the components $(a,b)$ of
$(1,2)\setminus P$. Their lengths sum to $1$. Put
$$\Theta(P):=\sum_{\rm gaps}\frac{(b-a)^2}{ab},\qquad\Theta_3(P):=\sum_{\rm gaps}\frac{(b-a)^3}{a^3},\qquad g(P):=\max_{\rm gaps}(b-a),$$
and define the *internal porosity* $\varpi(P)$ as the infimum, over closed intervals $K\subset[1,2]$ with $|K|>0$, of
(the longest open subinterval of $K$ disjoint from $P$)$/|K|$. Note $\Theta(P)\le\sum(b-a)^2\le g(P)\le1$.

For $0<r\le1$ let $\hat E_r(P):=\{0\}\cup\{\pm r2^{-j}t:j\ge1,\ t\in P\}\subset[-r,r]$ and $E_r(P):=\{e^{i\theta}:\theta\in\hat E_r(P)\}$. The
*blocks* are $r2^{-j}[1,2]$, $j\ge1$; consecutive blocks share an endpoint, which lies in $\hat E_r(P)$. $E_r(P)$ is closed
(it accumulates only at $1$), invariant under $z\mapsto\bar z$, and $|E_r(P)|=0$.

**Theorem 6.2 (block certificate)** [PROVED]. Let $P$ be a pattern and $0<r\le1$. Let $E\subset\mathbb T$ be closed with $|E|=0$,
$\bar E=E$, and $E\cap\{e^{i\theta}:|\theta|\le r\}=E_r(P)$. Then for every $J\ge1$:
$$b(E)\ \ge\ \frac{4J\log2-0.17}{4\pi+2\Theta(P)(J+\frac16)},\tag{6.1}$$
$$b(E)\ \ge\ \frac{4J\log2-0.17}{4\pi+\Theta(P)(J+\frac16)+2\Theta_3(P)(J+\frac13)} .\tag{6.2}$$
Letting $J\to\infty$: $\ b(E)\ \ge\ \max\Big\{\dfrac{2\log2}{\Theta(P)},\ \dfrac{4\log2}{\Theta(P)+2\Theta_3(P)}\Big\}$.

*Proof.* Take $\gamma:=r2^{-J}$ and $\beta:=r$ (both in $\hat E_r(P)$, as $1,2\in P$), the pair $F_{\gamma,\beta}$ of Corollary 4.2, and $h,k$ its
boundary values. Let $s$ be the average of $k$ on each $\ell\in\mathcal L(E)$, and $s:=0$ on $E$. Then $s$ is bounded, so $s\in\mathrm{Step}(E)$.

*Arcs.* Since $e^{\pm i\gamma},e^{\pm i\beta}\in E$, each $\ell\in\mathcal L(E)$ lies either inside $\{\gamma<|\theta|<\beta\}$ or inside the set where
$k=0$; in the latter case $s=k=0$ on $\ell$. Since $E\cap\{\gamma\le\theta\le\beta\}=\bigcup_{j=1}^J\{e^{ir2^{-j}t}:t\in P\}$, the arcs inside
$\{\gamma<\theta<\beta\}$ are exactly $\ell=(r2^{-j}a,r2^{-j}b)$, for $1\le j\le J$ and $(a,b)$ a gap of $P$; the arcs inside
$\{-\beta<\theta<-\gamma\}$ are their mirror images.

*Numerator.* $\bar E=E$ and $k$ is odd, so $s$ is odd. Then $\|s-c\|_1=\frac12(\|s-c\|_1+\|s+c\|_1)\ge\|s\|_1$, so
$\min_c\|s-c\|_1=\|s\|_1$. On each arc inside $\{\gamma<|\theta|<\beta\}$, $k$ has constant sign, and $|E|=0$, so
$\|s\|_1=\|k\|_1=4\log\frac{\sin(r/2)}{\sin(r2^{-J-1})}\ge4J\log2+4\log\rho_*\ge4J\log2-0.17$. This uses
$\sin(r2^{-J-1})\le r2^{-J-1}$ and $\sin(r/2)\ge\rho_*\,r/2$ (Lemma 5.2(b),(d)).

*Error.* Let $\rho_j:=\sin(r2^{-j})/(r2^{-j})$. For the arc $\ell=(r2^{-j}a,r2^{-j}b)$, put $\sigma_\ell=r2^{-j}(b-a)$. The half-angles
$r2^{-j-1}a<r2^{-j-1}b$ are at most $r2^{-j}$, so $\sin(r2^{-j-1}x)\ge\rho_j r2^{-j-1}x$. By Lemmas 5.1(a) and 5.2(e),
$$\int_\ell|k-\bar k|\le\frac{\sigma_\ell}2\cdot\frac{\sigma_\ell/2}{\rho_j^2(r2^{-j-1})^2ab}=\frac{(b-a)^2}{\rho_j^2\,ab}.$$
Summing over the gaps of $P$ and over both sides: $\|s-k\|_1\le2\Theta(P)\sum_{j=1}^J\rho_j^{-2}\le2\Theta(P)(J+\frac16)$. Here
Lemma 5.2(c) gives $\rho_j^{-2}\le1+\frac12(r2^{-j})^2\le1+\frac124^{-j}$, and $\sum_j\frac124^{-j}=\frac16$.
With $\|h\|_1<4\pi$ from (4.2), Lemma 1 gives (6.1).

For (6.2), apply Lemma 5.1(b) instead. The first term is half of the bound above. For the second, $k''$ is decreasing,
so $\max_\ell k''\le\frac12\sin^{-3}(r2^{-j-1}a)\le4/(\rho_j^3r^32^{-3j}a^3)$, which gives $\frac{\sigma_\ell^3}4\max_\ell k''\le(b-a)^3/(\rho_j^3a^3)$.
Per side and per block this is $\le\frac{\Theta(P)}2(1+\frac124^{-j})+\Theta_3(P)(1+4^{-j})$ (Lemma 5.2(c)). Summing over
$j\le J$ and both sides gives the denominator of (6.2).

*Limit.* (6.1) and (6.2) hold for each $J$, and their right-hand sides converge to the stated limits as $J\to\infty$. ∎

**Lemma 6.3 (intervals)** [PROVED]. Let $P$ be a pattern, $c_*(P):=\min\{g(P)/4,\ \varpi(P)/2,\ 1/2\}$, and $\hat E=\hat E_1(P)$.
(a) Every closed interval $K\subset[0,2)$ with $|K|=\lambda>0$ contains an open interval disjoint from $\hat E$ of length $\ge c_*\lambda$.
(b) Every closed interval $K\subset(-2,2)$ with $|K|=\lambda>0$ contains such an interval of length $\ge\frac{c_*}2\lambda$.
(c) By scaling, (a) and (b) hold for $\hat E_r(P)$ with $[0,2r)$ and $(-2r,2r)$ in place of $[0,2)$ and $(-2,2)$.
*Proof.* (a) Let $B_0:=[1,2]$ (note $\hat E\cap[1,2)=\{1\}$) and $B_j:=2^{-j}[1,2]$ for $j\ge1$ (with $\hat E\cap B_j=2^{-j}P$). Write $K=[u,v]$,
so $\lambda\le v<2$. Let $j_0\ge1$ be least with $2^{-j_0+1}\le v$; then $v<2^{-j_0+2}$ and $|B_{j_0}|=2^{-j_0}>v/4\ge\lambda/4$.
*Case 1:* $u\le2^{-j_0}$. Then $B_{j_0}\subset K$, and $B_{j_0}$ contains a gap of $2^{-j_0}P$ of length $2^{-j_0}g(P)>g(P)\lambda/4$.
*Case 2:* $u>2^{-j_0}$. Then $K\subset(2^{-j_0},2^{-j_0+2})\subset B_{j_0}\cup B_{j_0-1}$, and one of $K\cap B_{j_0}$, $K\cap B_{j_0-1}$ is an interval $K''$
of length $\lambda''\ge\lambda/2$. If $K''\subset B_0$, its interior is disjoint from $\hat E$. If $K''\subset B_j$ with $j\ge1$, then $2^jK''\subset[1,2]$, and by
definition of $\varpi(P)$ the interval $K''$ contains an open interval disjoint from $2^{-j}P=\hat E\cap B_j$, hence from $\hat E$, of length
$\ge\varpi(P)\lambda''\ge\varpi(P)\lambda/2$.
(b) The longer of $K\cap[0,\infty)$ and $K\cap(-\infty,0]$ has length $\ge\lambda/2$; apply (a), using $\hat E=-\hat E$. (c) is immediate. ∎

**Theorem 6.4 (porosity of block sets)** [PROVED]. $\operatorname{por}(E_1(P))\ge\min\{\frac1{2\pi},\frac{c_*(P)}2\}$.
*Proof.* Let $I$ be a closed arc, $L=|I|\le2\pi$. If $I\cap E_1(P)=\varnothing$, then $\rho(I)=1$. Suppose $I$ contains a point $e^{i\theta}$ with
$|\theta|\ge2$ and also meets $E_1(P)\subset\{|\theta|\le1\}$. Following $I$ from the second point to the first, the continuous function
$|\theta|$ passes from $\le1$ to $\ge2$. Hence $I$ contains one of the arcs $\{1<\pm\theta<2\}$, which has length $1\ge L/2\pi$ and
is free of $E_1(P)$. Otherwise $I\subset\{|\theta|<2\}$, i.e. $I=\{e^{i\theta}:\theta\in K\}$ for a closed interval $K\subset(-2,2)$, and Lemma
6.3(b) applies. ∎

---------------------------------------------------------------------------------------------------------------

## 7. Theorem A (geometric grids)

Let $P_N:=\{1+k/N:0\le k\le N\}$, so $E^{(N)}=E_1(P_N)$.

**Pattern constants** [PROVED].
- $\Theta(P_N)=\sum_{k=0}^{N-1}\frac{N^{-2}}{(1+\frac kN)(1+\frac{k+1}N)}=\frac1N\sum_{k=0}^{N-1}\Big[\frac1{1+\frac kN}-\frac1{1+\frac{k+1}N}\Big]=\frac1N\Big(1-\frac12\Big)=\frac1{2N}$.
- $\Theta_3(P_N)=N^{-3}\sum_{k<N}(1+\frac kN)^{-3}\le N^{-3}(1+N\int_0^1(1+x)^{-3}dx)=\frac3{8N^2}+\frac1{N^3}$.
- $g(P_N)=\frac1N$. $\ \varpi(P_N)\ge\min(\frac1N,\frac12)$: if $K\subset[1,2]$ contains two points of $P_N$, it contains a whole gap, of length
  $\frac1N\ge\frac{|K|}N$; otherwise $K$ minus at most one point has a component of length $\ge|K|/2$.
- So $c_*(P_N)=\frac1{4N}$.

**Theorem A** [PROVED]. For every $N\ge1$:
(i) $\frac1{8N}\le\operatorname{por}(E^{(N)})\le\frac1{4N+2}$;
(ii) $b(E^{(N)})\ge4\log2\cdot N$ and $b(E^{(N)})\ge\frac{8\log2\cdot N}{1+3/(2N)+4/N^2}$; for each $J\ge1$,
$b(E^{(N)})\ge\frac{4J\log2-0.17}{4\pi+(J+1/6)/N}$;
(iii) $b(E^{(N)})\ge\frac{\log2}2\operatorname{por}(E^{(N)})^{-1}$ and $\frac{b(E^{(N)})}{\log(1/\operatorname{por}E^{(N)})}\ge\frac{4N\log2}{\log(8N)}\to\infty$.

*Proof.* (i) The lower bound is Theorem 6.4: $\min\{\frac1{2\pi},\frac1{8N}\}=\frac1{8N}$. For the upper bound, let
$I=\{e^{i\theta}:|\theta|\le\frac12+\frac1{4N}\}$. The points of $\hat E$ in $[0,\frac12+\frac1{4N}]$ are $0$, the blocks $j\ge2$, and $\frac12$; the next
point $\frac12+\frac1{2N}$ lies outside $I$. So the components of $I\setminus E^{(N)}$ are the block gaps $2^{-j}/N\le\frac1{4N}$ ($j\ge2$) and
the two end pieces, of length $\frac1{4N}$. Hence $\rho(I)=\frac{1/(4N)}{1+1/(2N)}=\frac1{4N+2}$.
(ii) Theorem 6.2 with $r=1$ and $E=E^{(N)}$: $2\log2/\Theta=4N\log2$, and
$4\log2/(\Theta+2\Theta_3)\ge4\log2/(\frac1{2N}+\frac3{4N^2}+\frac2{N^3})$; the finite-$J$ bound is (6.1).
(iii) By (i), $\operatorname{por}^{-1}\le8N$ and $\log(1/\operatorname{por})\le\log(8N)$. ∎

NUMERICAL (`certificate_check.py`, exact porosity of truncations): $\operatorname{por}=\frac1{4N+2}$ exactly for $N=1,2,3,4,8,16$. The
exact certificate $1/e_\infty$ is $8N\log2$ (STATUS 7.2). The finite-$J$ certificates exceed the analytic finite-$J$ bounds
(e.g. $N=16$, $J=160$: certificate 31.2 versus bound 23.1).

---------------------------------------------------------------------------------------------------------------

## 8. Theorem B (Cantor-filled blocks)

Let $0<\delta<1$, $C^{(0)}=[1,2]$. $C^{(m+1)}$ is obtained by removing from each of the $2^m$ intervals of $C^{(m)}$, of length
$\ell_m:=(\frac{1-\delta}2)^m$, the concentric open interval of length $\delta\ell_m$. Put $C_\delta=\bigcap_mC^{(m)}$. It is closed and contains
$1,2$; $|C_\delta|=\lim(1-\delta)^m=0$; its gaps are $2^m$ intervals of length $\delta\ell_m$ for each $m\ge0$. So $C_\delta$ is a pattern,
$E_\delta=E_1(C_\delta)$, $g(C_\delta)=\delta$, and
$$\Theta(C_\delta)\le\sum\sigma^2=\delta^2\sum_{m\ge0}2^m\ell_m^2=\frac{\delta^2}{1-(1-\delta)^2/2}=\frac{2\delta^2}{1+2\delta-\delta^2}.\tag{8.1}$$

**Lemma 8.1 (Cantor lemma)** [PROVED]. $\varpi(C_\delta)\ge\frac25\delta(1-\delta)$.
*Proof.* Let $K\subset[1,2]$ be closed with $|K|=\lambda\in(0,1]$. Let $m\ge1$ be least with $\ell_m\le\frac45\lambda$ (we have $m\ge1$ since $\ell_0=1>\frac45\lambda$), so
$\ell_{m-1}>\frac45\lambda$.
(1) If $K$ contains a stage-$m$ interval $\Delta$, it contains the middle gap of $\Delta$, of length
$\delta\ell_m=\frac{\delta(1-\delta)}2\ell_{m-1}>\frac25\delta(1-\delta)\lambda$.
(2) Otherwise $K$ meets at most two stage-$m$ intervals (if it met three, it would contain the middle one).
(2a) If it meets two, they are consecutive, and $K$ contains the gap between them. That gap was removed at some stage
$m'\le m-1$, so its length is $\delta\ell_{m'}\ge\delta\ell_{m-1}>\frac45\delta\lambda$.
(2b) If it meets exactly one, $\Delta$, then $K\setminus\Delta$ has length $\ge\lambda-\ell_m\ge\lambda/5$, at most two components, and is
disjoint from $C_\delta$; one component has length $\ge\lambda/10$.
(2c) If it meets none, $\operatorname{int}K$ is free.
Since $\delta(1-\delta)\le\frac14$, $\min\{\frac25\delta(1-\delta),\frac45\delta,\frac1{10}\}=\frac25\delta(1-\delta)$. ∎

So $c_*(C_\delta)=\min\{\frac\delta4,\frac{\delta(1-\delta)}5,\frac12\}=\frac{\delta(1-\delta)}5$.

**Theorem B** [PROVED]. For every $0<\delta<1$:
(i) $\frac{\delta(1-\delta)}{10}\le\operatorname{por}(E_\delta)\le\frac\delta6$;
(ii) $b(E_\delta)\ge\frac{(1+2\delta-\delta^2)\log2}{\delta^2}\ge\frac{\log2}{\delta^2}$; for each $J$, $b(E_\delta)\ge\frac{4J\log2-0.17}{4\pi+4\delta^2(J+1/6)/(1+2\delta-\delta^2)}$;
(iii) $b(E_\delta)\ge\frac{(1-\delta)^2\log2}{100}\operatorname{por}(E_\delta)^{-2}$, which is $\ge\frac{\log 2}{400}\operatorname{por}(E_\delta)^{-2}$ if $\delta\le\frac12$.

*Proof.* (i) The lower bound is Theorem 6.4: $\min\{\frac1{2\pi},\frac{\delta(1-\delta)}{10}\}=\frac{\delta(1-\delta)}{10}$. For the upper bound, let
$I=\{e^{i\theta}:|\theta|\le\frac34\}$. In $[0,\frac34]$ the set $\hat E$ consists of $0$, the blocks $j\ge2$ (largest gap $\delta/4$), and
$\frac12(C_\delta\cap[1,\frac32])=\frac12(C_\delta\cap[1,\frac{3-\delta}2])$, because the stage-0 gap $(\frac{3-\delta}2,\frac{3+\delta}2)$ contains $\frac32$. The latter has
largest gap $\frac12\delta\ell_1=\frac{\delta(1-\delta)}4$, and the end piece $(\frac{3-\delta}4,\frac34]$ has length $\frac\delta4$. Hence $\rho(I)=\frac{\delta/4}{3/2}=\frac\delta6$.
(ii) Theorem 6.2 with $r=1$ and (8.1).
(iii) By (i), $\delta\le10\operatorname{por}/(1-\delta)$. ∎

NUMERICAL: $\operatorname{por}(E_\delta)=\delta/6$ exactly on truncations ($\delta=0.5,0.4,0.25,0.1,0.05$). The exact block errors are $\approx0.23$
times the analytic bound $2\delta^2S/\rho_j^2$ (factor $\approx2$ from Lemma 5.1(a) versus the true mean deviation, and $\approx2$ from
$1/(ab)\le1$). The certificate gives $\approx3/\delta^2$ (STATUS 7.2).

---------------------------------------------------------------------------------------------------------------

## 9. Proposition C (multi-scale lower bound)

**Proposition C** [PROVED]. Let $E$ be closed with $|E|=0$, $\varphi_0\in\mathbb R$, $0<\gamma<\beta\le1$, and
$e^{i(\varphi_0\pm\gamma)},e^{i(\varphi_0\pm\beta)}\in E$. Let $L=\log(\beta/\gamma)$. Let $Q=\sum_\ell\sigma_\ell^2/(a_\ell b_\ell)$, summed over the arcs
$\ell\in\mathcal L(E)$ of the form $\{e^{i(\varphi_0+t)}:a_\ell<t<b_\ell\}$ or $\{e^{i(\varphi_0-t)}:a_\ell<t<b_\ell\}$ with $\gamma\le a_\ell<b_\ell\le\beta$, where $\sigma_\ell=b_\ell-a_\ell$. Then
$$b(E)\ \ge\ \frac{4L-0.17-1.088\,Q}{4\pi+1.088\,Q}.$$
If $E$ is invariant under $e^{i(\varphi_0+t)}\mapsto e^{i(\varphi_0-t)}$, then $b(E)\ge\frac{4L-0.17}{4\pi+1.088Q}$. Consequently $b(E)\ge0.2\min(L,L/Q)$ whenever
$L\ge1$ and $Q\le L$.

*Proof.* Rotate $F_{\gamma,\beta}$ by $e^{i\varphi_0}$; (H), $\|h\|_1<4\pi$ and the boundary values rotate. Let $s$ be the arc averages of $k$,
as in Theorem 6.2. All arcs meeting $\{\gamma<|t|<\beta\}$ lie in it. By Lemma 5.1(a), Lemma 5.2(e), and $\sin(x/2)\ge\rho_*x/2$ for
$x\le1$, $\int_\ell|k-\bar k|\le\sigma_\ell^2/(\rho_*^2a_\ell b_\ell)$, so $\|s-k\|_1\le1.088\,Q$. Since $k$ is odd about $\varphi_0$,
$\min_c\|k-c\|_1=\|k\|_1=4\log\frac{\sin(\beta/2)}{\sin(\gamma/2)}\ge4L-0.17$. Hence $\min_c\|s-c\|_1\ge\|k\|_1-\|s-k\|_1$; in the symmetric case
$s$ is odd and $\min_c\|s-c\|_1=\|s\|_1=\|k\|_1$. Apply Lemma 1. For the last claim, the numerator is
$\ge4L-0.17-1.088L\ge2.74L$ and the denominator is $\le(4\pi+1.088)\max(1,Q)\le13.66\max(1,Q)$. ∎

*Special cases.* For $E^{(N)}$ with $\varphi_0=0$, $\gamma=2^{-J}$, $\beta=1$: $L=J\log2$ and, since $\sigma^2/(ab)$ is scale invariant,
$Q=2J\,\Theta(P_N)=J/N=L/(N\log2)$. For $E_\delta$: $Q=2J\,\Theta(C_\delta)\le4J\delta^2=4L\delta^2/\log2$. As $J\to\infty$ the symmetric
bound tends to $4L/(1.088Q)$, which is $4N\log2/1.088$ and $\ge\log2/(1.088\,\delta^2)$ respectively. These are Theorems A and B up
to the factor $1/\rho_*^2\approx1.088$, which Theorem 6.2 removes asymptotically. For $\mathcal E_n$ ($n\ge10$) take $\varphi_0=\pi/n$ (the midpoint of an arc; $\mathcal E_n$ is
symmetric about it), $\gamma=\pi/n$ and $\beta=(2I+1)\pi/n$ with $I=\lfloor(n/\pi-1)/2\rfloor\ge1$. The arcs on each side are
$((2i-1)\pi/n,(2i+1)\pi/n)$, $1\le i\le I$, so $Q=2\sum_{i=1}^{I}\frac{4}{(2i-1)(2i+1)}<4$ and $L=\log(2I+1)\ge\log(n/\pi)-\log 3$.
This gives $b(\mathcal E_n)\ge(4L-0.17)/(4\pi+4.36)$, the order $\log n$ of the lower bound, though with a worse constant than
Theorem E(a). ABGHV's §3.4 bound uses a single $\alpha$-arc.

---------------------------------------------------------------------------------------------------------------

## 10. Consequences

### 10.1 The conjecture is false

**Corollary 10.1** [PROVED, using [C1] only to place the sets in $S_0$]. There is no constant $B$ such that
$b_0(E)\le B\log(1/\operatorname{por}E)$ for all $E\in S_0$ of small porosity:
$E^{(N)}\in S_0$ by [C1] and Theorem A(i), $\operatorname{por}(E^{(N)})\le\frac1{4N+2}\to0$, and $b_0/\log(1/\operatorname{por})\ge4N\log2/\log(8N)\to\infty$.
Hence the ABGHV conjecture *"$b_0(E)\asymp\log(1/\operatorname{por}(E))$"* (§1.5.1; *"$b(E)\asymp\log[1/\operatorname{por}(E)]$ $(E\in S_0)$"*, §3.4) and the
"opposite estimate" to (4) asked about in §0.3.2 are false. So is Vymenets' *"$\gamma_{\mathcal H_1}(E)\le C\cdot\log\frac1{\operatorname{por}E}$"* ([Vy] p. 131),
since $\gamma_{\mathcal H_1}=b_0$ (Proposition 1.1). Quantitatively, for $0<\delta\le1/40$, put $\delta'=20\delta\le\frac12$. Then
$\operatorname{por}(E_{\delta'})\ge\frac{\delta'(1-\delta')}{10}\ge\frac{\delta'}{20}=\delta$, so
$$M(\delta):=\sup\{b_0(E):\operatorname{por}E\ge\delta\}\ \ge\ b_0(E_{\delta'})\ \ge\ \frac{\log2}{400}\,\delta^{-2}.$$

### 10.2 Vymenets' $\gamma_{A^1}$ conjecture is false

**Lemma 10.2** [PROVED]. If $E$ is closed and $|E|=0$, then $\gamma_{\mathcal H_1}(E)\le\sqrt2\,\gamma_{A^1}(E)$ (norms as in §1.4).
([Vy] p. 130 states *"Из сказанного в 2.0 ясно, что $\gamma_{\mathcal H_1}(E)\lesssim\gamma_{A^1}(E)$"*; we give the proof with the constant.)
*Proof.* Let $\gamma>\gamma_{A^1}(E)$, $f_1\in C^1(\mathbb T)$, $f_2\in C(\mathbb T)$, with $\max(\|f_1\|_{C^1},\|f_2\|_C)\le1$.
(1) *Make $f_2$ mean zero without changing $f_2|E$ or increasing the norm.* Take an open $O\supset E$ with $|O|<\varepsilon\le\pi$ and an
Urysohn function $\phi\in C(\mathbb T)$ with $0\le\phi\le1$, $\phi=0$ on $E$, $\phi=1$ off $O$. Put $\tilde f_2=(1-\phi)f_2+c\phi$, where
$c=-\int(1-\phi)f_2/\int\phi$. Then $|c|\le\varepsilon/(2\pi-\varepsilon)\le1$, $\tilde f_2$ is a pointwise convex combination of $f_2$ and $c$ (so
$\|\tilde f_2\|_\infty\le1$), $\tilde f_2|E=f_2|E$, and $\int\tilde f_2=0$.
(2) Let $h(e^{i\theta})=\int_0^\theta\tilde f_2$ and $F=f_1+ih\in C^1_{\mathbb C}(\mathbb T)$. Then $\|F\|_{C^1_{\mathbb C}}=\max(|f_1(1)|,\sup|f_1'+i\tilde f_2|)\le\sqrt2$.
(3) Take $G\in A^1$ with $G|E=F|E$, $G'|E=F'|E$ ($'=d/d\tau$), and $\|G\|_{A^1}\le\sqrt2\gamma$. Then $zG'(z)$ is the Poisson integral of $-i\,dG/d\tau$,
so it is continuous on $\bar{\mathbb D}$, $G\in C^1(\bar{\mathbb D})$, and $u:=\operatorname{Re}G\in\mathcal H_1$.
(4) $u|E=f_1|E$ and $D_\tau u|E=\operatorname{Re}F'|E=f_1'|E$. By Cauchy–Riemann on $\mathbb T$, $D_nu=D_\tau\operatorname{Im}G$, so $D_nu|E=\operatorname{Im}F'|E=\tilde f_2|E=f_2|E$.
(5) $\|u\|_{\mathcal H_1}=\max(|\operatorname{Re}G(1)|,\|\operatorname{Re}G'\|,\|\operatorname{Im}G'\|)\le\|G\|_{A^1}\le\sqrt2\gamma$. ∎

**Corollary 10.3** [PROVED]. $\gamma_{A^1}(E_\delta)\ge\frac{\log2}{\sqrt2\,\delta^2}$ and $\gamma_{A^1}(E_\delta)\operatorname{por}(E_\delta)\ge\frac{\log2}{10\sqrt2}\cdot\frac{1-\delta}\delta\to\infty$ $(\delta\to0)$.
So *"$\gamma_{A^1}(E)\le C\cdot\frac1{\operatorname{por}E}$ с абсолютными постоянными $C$"* ([Vy] p. 131) is false. Moreover
$\sup\{\gamma_{A^1}(E):\operatorname{por}E\ge\delta\}\ge\frac{\log2}{400\sqrt2}\delta^{-2}$ for $\delta\le1/40$. (Grids do not suffice here: they give only
$\gamma_{A^1}\gtrsim\operatorname{por}^{-1}$.) Note $\gamma_{A^1}(E_\delta)<\infty$ by the Bruna–Dyn'kin theorem ([Vy] p. 129–130, [C1]), though finiteness is
not needed for the disproof.

### 10.3 Section 0.3.2: no $\psi\asymp\Psi$ exists

ABGHV p. 531–532: *"it would be nice to find functions ψ and Ψ such that ψ(por(E)) ≤ $c_k$(E) ≤ Ψ(por(E)),
ψ(δ) ≍ Ψ(δ) (δ ↓ 0)"* ($c_k$ evidently means $b_k$). To refute this without any regularity assumption on $\psi,\Psi$, we need
sets with *exactly* the same porosity but very different $b_k$.

**Theorem D** [PROVED]. Let $n\ge8$, $r:=\pi/n$, and $P$ a pattern with $c_*(P)\ge2/n$. Put $E^\sharp:=\mathcal E_n\cup E_r(P)$, where
$\mathcal E_n=\{e^{2\pi im/n}\}$. Then $\operatorname{por}(E^\sharp)=\frac1n=\operatorname{por}(\mathcal E_n)$, $E^\sharp\in S_0$, and $b(E^\sharp)\ge2\log2/\Theta(P)$. In particular:
(a) for $n\ge8$, $P=P_N$, $N=\lfloor n/8\rfloor$: $b(E^\sharp)\ge4\log2\,\lfloor n/8\rfloor$;
(b) for $n\ge40$, $P=C_\delta$, $\delta=20/n$: $b(E^\sharp)\ge\frac{\log2}{400}n^2$.

*Proof.* *$\operatorname{por}(\mathcal E_n)=1/n$:* an arc containing a whole gap has a free subarc of length $2\pi/n\ge|I|/n$; otherwise it
contains at most one point and has ratio $\ge\frac12$; and arcs of length $\to2\pi$ give ratio $\to\frac1n$.
*$\operatorname{por}(E^\sharp)\le1/n$:* every free arc lies in a gap of $\mathcal E_n$, so long arcs give ratio $\to\frac1n$.
*$\operatorname{por}(E^\sharp)\ge1/n$:* call the gaps of $\mathcal E_n$ other than $(-\frac{2\pi}n,0)$ and $(0,\frac{2\pi}n)$ *clean*; they are free of $E^\sharp$, since
$E_r(P)\subset\{|\theta|\le r\}$. Let $I$ be a closed arc, $L=|I|$.
(i) If $I$ contains a clean gap, its ratio is $\ge\frac{2\pi/n}{2\pi}=\frac1n$.
(ii) If $I$ misses $\{|\theta|\le r\}$, then $I\cap E^\sharp=I\cap\mathcal E_n$. If $I$ contained two points of $\mathcal E_n$, it would contain a gap of
$\mathcal E_n$; a non-clean gap meets $\{|\theta|\le r\}$, so it would be clean, which is case (i). So $I$ contains at most one point,
and its ratio is $\ge\frac12$.
(iii) If $I$ meets $\{|\theta|\le r\}$ and contains no clean gap, then $I\subset\{|\theta|<\frac{4\pi}n\}$; otherwise it would contain the clean gap
$(\frac{2\pi}n,\frac{4\pi}n)$ or $(-\frac{4\pi}n,-\frac{2\pi}n)$, using $n\ge3$. So $I=[u,v]$ in angle, with $L<\frac{8\pi}n$.
 - If $v\ge\frac{2\pi}n$, then $u\le r$ and $I\supset(r,\frac{2\pi}n)$, which is free of length $\frac\pi n\ge\frac L8\ge\frac Ln$. The case $u\le-\frac{2\pi}n$ is
   symmetric.
 - Otherwise $I\subset(-\frac{2\pi}n,\frac{2\pi}n)$, where $E^\sharp=E_r(P)$. With $u'=\max(u,-r)$ and $v'=\min(v,r)$, the pieces $(u,u')$ and
   $(v',v)$ are free. If one has length $\ge r$, then $L\le2\max+2r\le4\max$ and the ratio is $\ge\frac14$. Else
   $I\subset(-2r,2r)$, and Lemma 6.3(c) gives ratio $\ge\frac{c_*}2\ge\frac1n$.
*Lower bound for $b$:* $E^\sharp$ is closed, null, conjugation-invariant, and $E^\sharp\cap\{|\theta|\le r\}=E_r(P)$, since the only point of
$\mathcal E_n$ there is $1$. Apply Theorem 6.2. $E^\sharp\in S_0$ by [C1].
(a) $c_*(P_N)=\frac1{4N}\ge\frac2n$ and $\Theta(P_N)=\frac1{2N}$.
(b) $\delta=\frac{20}n\le\frac12$, so $c_*(C_\delta)=\frac{\delta(1-\delta)}5\ge\frac{2}{n}$; and $\Theta(C_\delta)\le2\delta^2$ by (8.1), so $2\log2/\Theta\ge\log2/\delta^2$. ∎

**Corollary 10.4 (negative answer to §0.3.2)** [PROVED for $k=2$; for $k=0,1$ uses [C2], or [C3] for $k=0$]. Let $\delta_0>0$ and let
$\psi,\Psi:(0,\delta_0)\to(0,\infty)$ be **arbitrary** functions with $\psi(\operatorname{por}E)\le b_k(E)\le\Psi(\operatorname{por}E)$ for every porous $E$ with
$\operatorname{por}E<\delta_0$. Then for all integers $n>\max(40,1/\delta_0)$,
$$\Psi(1/n)\ \ge\ b_k(E^\sharp_n)\ \ge\ \frac{\log2}{400}\,n^2,\qquad \psi(1/n)\ \le\ b_k(\mathcal E_n)\ \le\ \frac2\pi\log n+2.39\quad(\text{Theorem E}),$$
so $\Psi(1/n)/\psi(1/n)\ge c\,n^2/\log n\to\infty$, and $\psi(\delta)\asymp\Psi(\delta)$ $(\delta\downarrow0)$ is impossible. In words: two porous sets
with the same porosity $\delta$ can have interpolation constants of orders $\log(1/\delta)$ and $\delta^{-2}$. Porosity alone determines
$b_k$ only up to the gap between $A\log(1/\delta)$ (ABGHV (4)) and at least $c\,\delta^{-2}$. Here $E^\sharp_n$ is Theorem D(b).

---------------------------------------------------------------------------------------------------------------

## 11. Theorem E: roots of unity, the sharp constant $2/\pi$

**Lemma 11.1 (Hilbert transform of the tent)** [PROVED]. Let $\Lambda(x)=(1-|x|)_+$ and $\mathcal H f(x)=\frac1\pi\mathrm{p.v.}\int_{\mathbb R}\frac{f(y)}{x-y}dy$. Then
$\mathcal H\Lambda(x)=\frac1\pi[(x+1)\log|x+1|-2x\log|x|+(x-1)\log|x-1|]$ (with $0\log0=0$). This is odd and $\ge0$ on $[0,\infty)$,
increasing on $[0,\frac1{\sqrt2}]$ and decreasing on $[\frac1{\sqrt2},\infty)$, with $\mathcal H\Lambda(\frac1{\sqrt2})<0.5611$, $\mathcal H\Lambda(1)=\frac{2\log2}\pi<0.4413$, and
$\mathcal H\Lambda(2)=\frac{3\log3-4\log2}\pi<0.1666$.
*Proof.* $\int_{-1}^1\frac{1-|y|}{x-y}dy=\int_0^1(1-y)[\frac1{x-y}+\frac1{x+y}]dy$. Use $\frac{1-y}{x-y}=1+\frac{1-x}{x-y}$ and $\frac{1-y}{x+y}=-1+\frac{1+x}{x+y}$, and
integrate (as a principal value for $|x|<1$). Then $\pi(\mathcal H\Lambda)'(x)=\log|1-x^{-2}|$, which is $>0$ on $(0,\frac1{\sqrt2})$ and $<0$ on
$(\frac1{\sqrt2},1)\cup(1,\infty)$. Also $\mathcal H\Lambda(0)=0$ and $\mathcal H\Lambda(x)\sim\frac1{\pi x}\to0$ (a second difference of $x\log x$). NUMERICAL
check of the formula against quadrature: `roots_check.py`. ∎

**Lemma 11.2** [PROVED]. For $0<|u|\le\pi$: $|\cot\frac u2-\frac2u|\le\frac2{\pi^2}|u|$.
*Proof.* $\frac2u-\cot\frac u2=\sum_{k\ge1}\frac{4u}{4\pi^2k^2-u^2}$ (Mittag-Leffler), so $\frac1u(\frac2u-\cot\frac u2)$ increases in $|u|<2\pi$. At $u=\pi$ it
equals $\frac4{\pi^2}\sum\frac1{4k^2-1}=\frac2{\pi^2}$. ∎

**Theorem E** [PROVED as tagged]. Let $\mathcal E_n=\{e^{2\pi im/n}:0\le m<n\}$.
(a) [PROVED] For $n\ge4$ and $b\in\{b_0,b_1,b_2,\gamma_{\mathcal H_1}\}$: $b(\mathcal E_n)\ge\frac2\pi(\log n-\log\log n)-1.8$ (and $-1.55$ for even $n$).
(b) [PROVED] For $n\ge8$: $b_2(\mathcal E_n)\le\frac2\pi\log n+2.39$. Hence [C2] $b_0(\mathcal E_n)=b_1(\mathcal E_n)=b_2(\mathcal E_n)\le\frac2\pi\log n+2.39$.
(c) $\lim_{n\to\infty}b_k(\mathcal E_n)/\log n=2/\pi$ for $k=2$ [PROVED], and for $k=0,1$ [PROVED modulo [C2]]. Equivalently
$b_k(\mathcal E_n)\sim\frac2\pi\log\frac1{\operatorname{por}\mathcal E_n}$.

*Proof of (a).* Let $K=\log n$, $r=1-K/n\in(0,1)$, and $F(z)=\frac1{2\pi}\frac{1+rz}{1-rz}$. $F$ is analytic near $\bar{\mathbb D}$, so (H) holds, and
$F^*=h+ik$ with $h=P_r/2\pi>0$, $\|h\|_1=1$, $k=Q_r/2\pi$, where $Q_r(t)=\frac{2r\sin t}{1-2r\cos t+r^2}$. Let $s$ be the arc averages of $k$.
$\mathcal E_n$ is conjugation-invariant and $k$ is odd, so $s$ is odd and $\min_c\|s-c\|_1=\|s\|_1$. Since $Q_r>0$ on $(0,\pi)$ and
$\int_0^\pi Q_r=2\log\frac{1+r}{1-r}$, we get $\|k\|_1=\frac2\pi\log\frac{1+r}{1-r}=\frac2\pi\log\frac{2n-K}K\ge\frac2\pi(\log n-\log\log n)$. For even $n$ no
arc contains $0$ or $\pi$, so $\|s\|_1=\|k\|_1$. For odd $n$ the arc $\ell^*$ centred at $\pi$ has $s=0$ and $\int_{\ell^*}|k|\le\frac{2\pi}n\cdot\frac1n$, since
$|Q_r|\le2\sin\frac\pi n$ there. $Q_r$ is unimodal on $[0,\pi]$ with maximum $\frac{2r}{1-r^2}$, so $\mathrm{TV}(k)=\frac{4r}{\pi(1-r^2)}$. Lemma 5.1(a)
summed over the $n$ arcs gives
$\|s-k\|_1\le\frac\pi n\mathrm{TV}(k)=\frac{4r}{n(1-r^2)}\le\frac4{K(2-K/n)}\le\frac{2.42}{\log n}$ (using $K/n\le\frac{\log4}4$ for $n\ge4$). With $X=\log n$ and
$Y=\log X$, Lemma 1 gives
$b\ge\frac{\frac2\pi(X-Y)-2\pi n^{-2}}{1+2.42/X}\ge\frac2\pi(X-Y)-\frac2\pi\cdot2.42-\frac{2\pi}{n^2}$, using $\frac{(X-Y)X}{X+c}\ge X-Y-c$. ∎(a)

*Proof of (b).* Let $\|f\|_{C^1(\mathcal E_n)}<1$, and pick $F\in C^1(\mathbb T)$ with $F|\mathcal E_n=f$, $|F(1)|<1$, $\|F'\|_\infty<1$. Let $\theta_m=2\pi m/n$, $f_m=f(e^{i\theta_m})$,
and $y_m=\frac n{2\pi}(f_{m+1}-f_m)$; then $|y_m|<1$ and $\sum y_m=0$. Let $w=\pi/n$, $c_m=(2m+1)w$, $\varphi_m(\theta)=2\Lambda((\theta-c_m)/w)$, and $g=\sum_my_m\varphi_m$:
a continuous piecewise-linear function with $|g|\le2$, $\int_{\theta_m}^{\theta_{m+1}}g=2wy_m=f_{m+1}-f_m$, and $\int_{\mathbb T}g=0$. Let $U(\theta)=f_0+\int_0^\theta g$, so
$U(\theta_m)=f_m$, and let $u=P[U]$ be its Poisson integral.

*Claim 1: $u\in\mathcal H^1$, $D_\tau u=g$, $D_nu=\tilde g$, where $\tilde g(x)=\frac1{2\pi}\int_{-\pi}^{\pi}(g(x-t)-g(x))\cot\frac t2\,dt$* (absolutely convergent; it
equals the p.v. integral (5)). Integrating by parts twice ($g'$ is a step function), $|\hat g(k)|\le C/k^2$, so $\sum|\hat g(k)|<\infty$. Since
$\hat U(k)=\hat g(k)/(ik)$, the series $\partial_\theta u=\sum_{k\ne0}\hat g(k)r^{|k|}e^{ik\theta}$ and $r\partial_ru=\sum_{k\ne0}(-i\operatorname{sgn}k)\hat g(k)r^{|k|}e^{ik\theta}$ converge
absolutely and uniformly on $\bar{\mathbb D}$. So $\nabla u\in C(\bar{\mathbb D})$, $u\in\mathcal H^1$, $D_\tau u=g$, and $D_nu=\lim_{r\uparrow1}\frac1{2\pi}\int g(x-t)Q_r(t)dt$. Since $Q_r$ is odd,
$|Q_r(t)|\le|\cot\frac t2|$ (equivalent to $2r\le1+r^2$) and $|g(x-t)-g(x)||\cot\frac t2|\le2\|g'\|_\infty$, dominated convergence gives
$D_nu=\tilde g$. Also $u(1)=f_0$.

*Claim 2: $\|\tilde g\|_\infty\le\frac2\pi\log n+2.39$ for $n\ge8$.* $|\tilde g(x)|\le\sum_m|\tilde\varphi_m(x)|$. Fix $x$ and $m_0$ with $x=c_{m_0}+\varsigma w$, $|\varsigma|\le1$.
- *Near terms* ($m=m_0,m_0\pm1$): for $\tau\in\operatorname{supp}\varphi_m$, $|x-\tau|\le4w\le\pi$. Write $\cot\frac u2=\frac2u+R(u)$. The $\frac2u$ part gives the line
  Hilbert transform $2\,\mathcal H\Lambda((x-c_m)/w)$. The $R$ part is $\le\frac1{2\pi}\cdot2w\cdot\frac2{\pi^2}\cdot4w=\frac8{\pi n^2}$ (Lemma 11.2). By evenness in
  $\varsigma$ and Lemma 11.1, the near terms total at most
  $2[\mathcal H\Lambda(\tfrac1{\sqrt2})+\mathcal H\Lambda(1)+\mathcal H\Lambda(2)]+\frac{24}{\pi n^2}<2.3380+\frac{24}{\pi n^2}$.
- *Far terms*: $x\notin\operatorname{supp}\varphi_m$, so $|\tilde\varphi_m(x)|\le\frac1{2\pi}\int\varphi_m|\cot\frac{x-\tau}2|d\tau\le\frac1n\cot\frac{d_m}2$, with $d_m=\operatorname{dist}(x,\ell_m)$.
  Assign each far arc to the side (counterclockwise or clockwise) on which its centre is within $\pi$ of $x$. On each
  side the $i$-th far arc ($i\ge1$) has $d_m\ge2iw$, so, since $\cot\frac u2$ is decreasing,
  $\sum_{\rm side}\frac1n\cot\frac{d_m}2\le\frac1{2\pi}[2w\cot w+\int_{2w}^\pi\cot\frac u2du]\le\frac1\pi(1+\log\frac1{\sin w})$, using $w\cot w\le1$.
- Total: $\|\tilde g\|_\infty\le2.3380+\frac{24}{\pi n^2}+\frac2\pi(1+\log\frac1{\sin(\pi/n)})$. For $n\ge8$ this is $\le\frac2\pi\log n+2.382$, using
  $\log\frac1{\sin(\pi/n)}\le\log n-\log\pi+0.0259$ (the left side minus $\log\frac n\pi$ is increasing in $\frac\pi n$, and equals $0.02584$ at $n=8$),
  $\frac{24}{64\pi}<0.1194$, and $\frac2\pi(1-\log\pi+0.0259)<-0.0756$: $\ 2.3380+0.1194-0.0756=2.3818$.

Hence $u|\mathcal E_n=f$ and $\|u\|_{\mathcal H^1}=\max(|f_0|,\|g\|_\infty,\|\tilde g\|_\infty)\le\max(1,2,\frac2\pi\log n+2.39)=\frac2\pi\log n+2.39$. ∎(b)

(c) follows from (a), (b). NUMERICAL (`roots_check.py`): $\sup_x\sum_m|\tilde\varphi_m(x)|\approx\frac2\pi\log n+1.03$ for $n=8,16,32,64$, which
respects the proved $+2.39$. The Lemma 1 values with $K=\log n$ and the exact step error (e.g. $n=2^{14}$: 4.69) exceed the
stated lower bound (3.18 for $n=2^{14}$).
STATUS 7.3 has the LP values for the two-block data.

---------------------------------------------------------------------------------------------------------------

## 12. Claim ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 2.1 (porous ⇒ null), Lemma 2.2 ($L^1$ duality), Lemma 2.3 (pairing), Lemma 2.5 ($zG'\in A$) | PROVED |
| 2 | Corollary 2.4: $\int\tilde h\tilde\psi=\int h\psi$ for $h,\tilde h\in L^1$, $\psi\in\mathcal A$ | PROVED modulo [C4b] (not load-bearing) |
| 3 | Lemma 1 (test pairs) for $b_0,b_1,b_2,\gamma_{\mathcal H_1}$ | PROVED |
| 4 | Proposition 4.1: closed form of the pair, (H) by domination, $\|h_\alpha\|_1=2(\pi-\alpha)$ | PROVED (formula also NUMERICAL-checked) |
| 5 | Theorem 6.2 (block certificate), Lemma 6.3, Theorem 6.4 | PROVED |
| 6 | Theorem A: $\frac1{8N}\le\operatorname{por}\le\frac1{4N+2}$, $b\ge4N\log2$, $b\ge8N\log2/(1+\frac3{2N}+\frac4{N^2})$ | PROVED |
| 6' | $\operatorname{por}(E^{(N)})=\frac1{4N+2}$ exactly; the certificate's exact limit value is $8N\log2$ (STATUS 7.2) | NUMERICAL |
| 7 | Theorem B: $\frac{\delta(1-\delta)}{10}\le\operatorname{por}\le\frac\delta6$, $b\ge(1+2\delta-\delta^2)\log2/\delta^2$ | PROVED |
| 7' | $\operatorname{por}(E_\delta)=\delta/6$ exactly; certificate $\approx3/\delta^2$ | NUMERICAL |
| 8 | Proposition C | PROVED |
| 9 | Corollary 10.1 (conjecture false; $M(\delta)\ge\frac{\log2}{400}\delta^{-2}$) | PROVED (+[C1] for scope) |
| 10 | Proposition 1.1 ($\gamma_{\mathcal H_1}=b_0$), Lemma 10.2 ($\gamma_{\mathcal H_1}\le\sqrt2\gamma_{A^1}$), Corollary 10.3 (Vymenets' $\gamma_{A^1}$ conjecture false) | PROVED (norm of $C^1_{\mathbb C}$ as in §1.4) |
| 11 | Theorem D (exact porosity $1/n$, $b\ge\frac{\log2}{400}n^2$) | PROVED |
| 12 | Corollary 10.4 (no $\psi\asymp\Psi$, arbitrary $\psi,\Psi$) | PROVED for $k=2$; $k=0,1$ via [C2] |
| 13 | Theorem E(a) lower bound; E(b) for $b_2$ | PROVED |
| 14 | Theorem E for $b_0,b_1$ (upper bound) | PROVED modulo [C2] |
| 15 | $M(\delta)\asymp\delta^{-2}$; two-sided multi-scale characterization (STATUS 5.6) | CONJECTURE (open) |

Not attempted: any explicit upper bound on $M(\delta)$ (NOTE item E).

---------------------------------------------------------------------------------------------------------------

## 13. What an auditor should check first (load-bearing steps)

1. **Lemma 1 (§3).**
   - Step 1: the datum $(w|E,w'|E,0)$ has norm $\le\|w\|_{C^1}\le1$ under ABGHV's quotient/Jet/max norms, and the $|u(1)|$ term is
     never used.
   - Step 2: $\int sw'=\int sD_\tau u$, using only $u=w$ on $E$, $s=0$ on $E$, and the endpoints of the complementary arcs lying in $E$.
   - Step 3: the sign in $\int k\chi=\int h\psi$ with $\Phi=zG'=D_nu-iD_\tau u$ (Lemma 2.5) and Lemma 2.3.
   - Step 4: Lemma 2.2.
2. **Proposition 4.1 (§4).**
   - The branch of $\log\kappa_\alpha$ and the boundary values $\arg\kappa_\alpha\in\{0,-\pi\}$.
   - The identity $\frac{1+e^{it}}{1-e^{it}}=i\cot\frac t2$.
   - The domination near $e^{\pm i\alpha}$ and $z=1$, which gives (H) without Hardy-space theory.
   - $h_\alpha\ge0$ together with $\int h_\alpha=2\pi\operatorname{Re}F_\alpha(0)=2(\pi-\alpha)$.
3. **Theorem 6.2 (§6).**
   - The complementary arcs in $(\gamma,\beta)$ are exactly the scaled gaps.
   - Oddness gives $\min_c\|s-c\|_1=\|k\|_1$.
   - The per-gap error $\le(b-a)^2/(\rho_j^2ab)$: the half-range bound times $\operatorname{osc}\cot$ via $\sin(\sigma/2)/(\sin\sin)$.
   - The sum $\le2\Theta(P)(J+\frac16)$.
   - The $J\to\infty$ step is not an interchange of limits: each $J$ gives a valid bound.
4. **The pattern constants and porosity (§§6–8).**
   - $\Theta(P_N)=\frac1{2N}$ (telescoping) and $\Theta(C_\delta)\le2\delta^2/(1+2\delta-\delta^2)$.
   - Lemma 6.3's "full block vs. at most two blocks" dichotomy, and the Cantor Lemma 8.1.
   - The two explicit extremal arcs $\{|\theta|\le\frac12+\frac1{4N}\}$ and $\{|\theta|\le\frac34\}$.
5. **Consequences (§10–11).**
   - The norm conventions for $\gamma_{A^1}$ in Lemma 10.2.
   - The case analysis giving $\operatorname{por}(\mathcal E_n\cup E_{\pi/n}(P))=1/n$ exactly (Theorem D).
   - Theorem E(b): Lemma 11.1 (tent Hilbert transform and its monotonicity), the near/far split, and the use of the CITED
     $b_0=b_2$ only for $k=0,1$.

---------------------------------------------------------------------------------------------------------------

## 14. Numerics (NUMERICAL; scripts in `code/constructor/`, raw outputs in `/agent/work/abghv/constructor_*.txt`)

- `check_pair.py` (3 s): the closed forms of $h_\alpha,k_\alpha$ match $H_\alpha(re^{it})$ at $r=1-10^{-9}$ (errors $\le2\cdot10^{-7}$);
  $H_\alpha(0)=\pi(\pi-\alpha)$; $\int h_\alpha=2(\pi-\alpha)$ to 15 digits for $\alpha\in\{10^{-3},0.05,0.3,1,2.5\}$; $\min h_\alpha\ge0$ on a grid;
  $|\hat k_\alpha(n)+i\operatorname{sgn}(n)\hat h_\alpha(n)|\le9\cdot10^{-7}$ for $|n|\le50$; $\|h_\gamma-h_1\|_1\to4\pi-2$ slowly ($10.26$ at $\gamma=10^{-3}$), which
  explains STATUS's "$C_h\approx10.57$".
- `certificate_check.py` (2 s):
  - Over 20000 random arcs, the exact per-arc error divided by the bound is $\le0.5000$ for the half-range bound,
    $\le0.49996$ for the Proposition C bound, and $\le0.9998$ for the refined bound (so all three hold, and the refined one is
    sharp).
  - The Theorem A finite-$J$ certificates exceed the analytic finite-$J$ bounds for all $(N,J)$ tested.
  - Exact porosities of truncations: $\frac1{4N+2}$ and $\frac\delta6$.
  - Theorem D sets: $\operatorname{por}=1/n$ exactly for $n=16,24,40,64$.
- `roots_check.py` (150 s):
  - The tent Hilbert transform formula agrees with direct quadrature; its maximum is $0.561100$ at $1/\sqrt2$.
  - $\sup\sum|\tilde\varphi_m|$ is $2.350$, $2.790$, $3.231$, $3.672$ for $n=8,16,32,64$, against the bounds $3.714$, $4.155$, $4.596$, $5.038$.
  - The Lemma 1 lower bounds with $K=\log n$ exceed the stated explicit bound for every $n$ tested.
