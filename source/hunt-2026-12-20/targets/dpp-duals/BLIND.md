# P014: blind reconstruction (the Dunford-Pettis property of l_infinity-sums and of the sums of the duals)

Reconstructed by an independent AI worker on a separate machine from the statement alone (it opened no file of the repository and searched no literature), received 22 December 2026, 09:20 UTC. Verdict: **RECONSTRUCTED** (both parts). Text as received.

---

**Verdict: RECONSTRUCTED.** Both parts are proved in full below.

**Route.**
- **(a)** W contains, as a complemented subspace, the l_infinity-sum of the X_n^* with each X_n^* repeated over all injections omega: {1..n} → leaves.
  - Take w_i to be the dual atom at the leaf omega(i), and phi_i the average over omega of the atom at omega(i). Then <w_i, phi_i> = 1.
  - Dual atoms at distinct leaves satisfy an upper p'-estimate, so w_i → 0 weakly.
  - The law of large numbers on the first k levels bounds averages of N of the phi_i by (1+2^k N^{-1/2})/prod_{l≤k}(1+eta_l), so phi_i → 0 weakly.
- **(b)** The key lemma compares measures. If mu_x is the optimal ("greedy") measure for x ≥ 0, every other admissible measure has density bounded in L²(x mu_x). Below level m, its excess over 1 is at most eps_m → 0 in L². This gives almost additivity far from the root. The rest goes as follows:
  - Weakly null sequences of Y are uniformly integrable in every fibre over beta N.
  - They can be truncated and centred exactly over finite partitions, and the resulting Riesz products stay bounded in Y.
  - Averaging over signs gives an l_1 lower estimate for (phi_j), which contradicts phi_j → 0 weakly.

**Notes.**
- **Bourgain's paper:** I could not open it, because the AMS site answered with a connection-verification page. Nothing is cited, the proof is self-contained, and I did not check the remark that this answers his 1981 question.
- **Blindness:** I opened no file of the repository. While looking for a copy of the paper by file name (hunt folder excluded), I saw the directory name `problems/p025-c-failing-dunford-pettis-property` and did not open it.
- **Numerical checks:** random tests on trees up to depth 10 found no violation of the inequalities in Lemmas 1, 2, 4 and 8, Corollary 5, Proposition 7 (Step 3) and the Riesz product step. They are not part of the proof.
- **Repository and posting:** no commits, pushes, pull requests or posts. The write-up is also in `/tmp/BLIND.md`.

---

# Complete write-up

## Statement (verbatim)

A Banach space X has the Dunford-Pettis property (DPP) if <x_i, phi_i> -> 0 whenever x_i -> 0 weakly in X and phi_i -> 0 weakly in X^*. For Banach spaces X_1, X_2, ... let (sum X_n)_infinity be the l_infinity-sum (all bounded sequences x = (x_n), x_n in X_n, with the sup norm).

Let eta_l = 1/(4l), l = 1, 2, 3, ... (only 0 < eta_l <= 1/4, sum eta_l = infinity, sum eta_l^2 < infinity should matter). For L >= 0 let X_L be the space of all real functions f on {0,1}^L with norm ||f|| = V_empty(f), where V_s(f), s a finite 0-1 sequence of length at most L, is computed backwards along the dyadic tree:
V_t(f) = |f(t)| for t in {0,1}^L;
V_s(f) = (V_{s0}(f) + V_{s1}(f))/2 + eta_{m+1} |V_{s0}(f) - V_{s1}(f)|/2 for s in {0,1}^m, m < L.

Theorem. (a) The space W = (sum over L >= 1 of X_L^*)_infinity does NOT have the Dunford-Pettis property.
(b) The space Y = (sum over L >= 1 of X_L)_infinity has the Dunford-Pettis property.
(So the DPP of an l_infinity-sum of finite dimensional spaces does not pass to the l_infinity-sum of the duals, which answers a question of Bourgain from 1981.)

## 0. The spaces X_L

Notation: \(\Gamma_L=\{0,1\}^L\); \([s]=\{t\in\Gamma_L: t|m=s\}\) for \(|s|=m\le L\); \(v_+=\max(v,0)\); \(\mathbb N=\{1,2,\dots\}\).

Let \(M_L\) be the set of probability measures \(\mu\) on \(\Gamma_L\) such that for every \(s\), \(|s|=m<L\), there is \(\theta_s\in[-\eta_{m+1},\eta_{m+1}]\) with \(\mu([s0])=\frac{1+\theta_s}2\mu([s])\), \(\mu([s1])=\frac{1-\theta_s}2\mu([s])\). Each \(\mu\in M_L\) charges every point; \(\mu(\cdot|s)\) is the conditional probability on \([s]\). The uniform measure \(\lambda\) is in \(M_L\).

**(0.1)** For \(f\in X_L\), \(\mu\in M_L\), \(|s|=m\le m'\le L\):

\[V_s(f)\ \ge\sum_{s'\supseteq s,\ |s'|=m'}\mu([s']|s)\,V_{s'}(f),\qquad\text{in particular } V_s(f)\ge\int|f|\,d\mu(\cdot|s).\]

Equality holds for all \(s,m'\) if \(\mu=\mu_f\) is the *greedy measure*: \(\theta_s=\eta_{m+1}\) if \(V_{s0}(f)\ge V_{s1}(f)\), \(\theta_s=-\eta_{m+1}\) otherwise.

Proof: for \(a,b\ge0\), \(|\theta|\le\eta\) we have \(\frac{1+\theta}2a+\frac{1-\theta}2b=\frac{a+b}2+\theta\frac{a-b}2\le\frac{a+b}2+\eta\frac{|a-b|}2\), with equality for \(\theta=\eta\,\mathrm{sgn}(a-b)\). Iterate. \(\square\)

So \(V_s(f)=\max_{\mu\in M_L}\int|f|d\mu(\cdot|s)\). Hence each \(V_s\) is a seminorm, monotone in \(|f|\); \(\|1\|=1\); and

**(0.2)** if \(V_s(g)\le V_s(f)+cV_s(h)\) for all \(|s|=m\), then \(\|g\|\le\|f\|+c\|h\|\) (use (0.1) at the root with \(\mu_g\), \(m'=m\)).

## 1. Part (a)

Used: \(0<\eta_l\le1/4\), \(\sum\eta_l=\infty\). Let \(P_k=\prod_{l\le k}(1+\eta_l)\to\infty\). For a leaf \(t\in\Gamma_L\), \(\|1_{\{t\}}\|=\max_\mu\mu(\{t\})=\alpha_L:=\prod_{l\le L}\frac{1+\eta_l}2\). Put \(u_t=\alpha_L^{-1}1_{\{t\}}\in X_L\) and \(u_t^*\in X_L^*\), \(u_t^*(f)=\alpha_Lf(t)\). Then \(\|u_t\|=1\), \(u_t^*(u_t)=1\), and \(\|u_t^*\|\le1\) because \(|u_t^*(f)|=\|f1_{\{t\}}\|\le\|f\|\).

**Lemma 1.** Let \(t_1,\dots,t_N\in\Gamma_L\), \(k\le L\), \(n_s=\#\{i:t_i\in[s]\}\) for \(|s|=k\). Then \(\|\frac1N\sum_iu_{t_i}\|\le\frac1{P_k}\max_{|s|=k}\frac{2^kn_s}N\).

Proof. For \(\mu\in M_L\), \(\mu(\{t_i\})\le\mu([t_i|k])\prod_{k<l\le L}\frac{1+\eta_l}2\), and \(\alpha_L=2^{-k}P_k\prod_{k<l\le L}\frac{1+\eta_l}2\). So \(\int u_{t_i}d\mu\le\frac{2^k}{P_k}\mu([t_i|k])\), and \(\int\frac1N\sum_iu_{t_i}d\mu\le\frac{2^k}{NP_k}\sum_{|s|=k}n_s\mu([s])\le\frac1{P_k}\max_s\frac{2^kn_s}N\). \(\square\)

**Lemma 2.** Let \(2^{1/p}=8/5\) (so \(1<p<2\)), \(\frac1p+\frac1{p'}=1\). For distinct leaves \(t_1,\dots,t_N\in\Gamma_L\), \(\|\sum_iu^*_{t_i}\|_{X_L^*}\le N^{1/p'}\).

Proof. First, \(\|\sum_ib_iu_{t_i}\|\ge(\sum b_i^p)^{1/p}\) for \(b_i\ge0\). Let \(g=\sum b_iu_{t_i}\), \(U_s=V_s(g)\prod_{l\le|s|}\frac{1+\eta_l}2\). Then \(U_{t_i}=b_i\), \(U_t=0\) at the other leaves, \(U_\emptyset=\|g\|\), and with \(\eta=\eta_{|s|+1}\)

\[U_s=\max(U_{s0},U_{s1})+\tfrac{1-\eta}{1+\eta}\min(U_{s0},U_{s1})\ge\max(U_{s0},U_{s1})+\tfrac35\min(U_{s0},U_{s1}).\]

For \(0\le b\le a\) we have \(a+\frac35b\ge(a^p+b^p)^{1/p}\): let \(a=1\); \(h(b)=(1+b^p)^{1/p}\) is convex with \(h(0)=1\), \(h(1)=8/5\). So \(U_s^p\ge U_{s0}^p+U_{s1}^p\); induct. Now let \(\|f\|\le1\), \(b_i=\alpha_L|f(t_i)|\). Then \(\sum_ib_iu_{t_i}=|f|1_{\{t_1,\dots,t_N\}}\) has norm \(\le1\), so \(|\sum_iu^*_{t_i}(f)|\le\sum b_i\le N^{1/p'}(\sum b_i^p)^{1/p}\le N^{1/p'}\). \(\square\)

**Lemma 3.** Let \((z_i)\) be a sequence in a Banach space and \(\delta_N=\sup\{\|\frac1N\sum_{i\in A}z_i\|:|A|=N\}\to0\). Then \(z_i\to0\) weakly.

Proof. Otherwise there are a functional \(\Psi\), \(\epsilon>0\), an infinite \(I\) with \(\Psi(z_i)\ge\epsilon\), \(i\in I\); averaging over \(A\subset I\), \(\epsilon\le\|\Psi\|\delta_N\to0\). \(\square\)

**The space E.** Let \(\Omega_n\) be the (finite, nonempty) set of injections \(\omega:\{1,\dots,n\}\to\Gamma_n\), \(T=\{(n,\omega):n\ge1,\omega\in\Omega_n\}\), \(E=(\sum_{(n,\omega)\in T}X_n^*)_\infty\).

*It suffices that E fails the DPP.* For \(n\le L\) let \(J:X_n\to X_L\), \((Jf)(t)=f(t|n)\), and \(Q:X_L\to X_n\), \((Qg)(s)=\int g\,d\lambda(\cdot|s)\). Then \(QJ=\mathrm{id}\), \(\|J\|\le1\), and \(\|Q\|\le1\) since \(|Qg(s)|\le V_s(g)\) for \(|s|=n\) and by (0.1). So \(J^*Q^*=\mathrm{id}\) on \(X_n^*\). Take an injection \(\iota:T\to\mathbb N\) with \(\iota(n,\omega)\ge n\) (enumerate \(\Omega_1\), then \(\Omega_2\), ...). Using \(Q^*\) resp. \(J^*\) in the coordinates \(\iota(n,\omega)\) (and 0 elsewhere) we get contractions \(\mathcal J:E\to W\), \(\mathcal P:W\to E\) with \(\mathcal P\mathcal J=\mathrm{id}_E\). If \(w_i\to0\) weakly in \(E\) and \(\phi_i\to0\) weakly in \(E^*\), then \(\mathcal Jw_i\to0\), \(\mathcal P^*\phi_i\to0\) weakly and \(\langle\mathcal Jw_i,\mathcal P^*\phi_i\rangle=\langle w_i,\phi_i\rangle\).

**The sequences.** Let \(w_i(n,\omega)=u^*_{\omega(i)}\) if \(n\ge i\), \(=0\) if \(n<i\). Fix a free ultrafilter \(\mathcal U\) on \(\mathbb N\), and let \(\phi_i(w)=\lim_{n\to\mathcal U}\frac1{|\Omega_n|}\sum_{\omega\in\Omega_n}\langle w(n,\omega),u_{\omega(i)}\rangle\) (only \(n\ge i\) matter). Then \(\phi_i(w_i)=1\) for all \(i\).

*\(w_i\to0\) weakly.* For \(|A|=N\) and each \((n,\omega)\) the leaves \(\omega(i)\), \(i\in A\), \(i\le n\), are distinct. By Lemma 2, \(\|\frac1N\sum_{i\in A}w_i\|\le N^{1/p'-1}=N^{-1/p}\). Use Lemma 3.

*\(\phi_i\to0\) weakly.* Let \(|A|=N\), \(k\ge1\), \(n\ge\max(k,\max A)\), and let \(\omega\) be uniformly distributed on \(\Omega_n\), \(n_s=\#\{i\in A:\omega(i)\in[s]\}\), \(|s|=k\). Each \(\omega(i)\) is uniform on \(\Gamma_n\) and \(\mathbb P(\omega(i),\omega(i')\in[s])=2^{-k}\frac{2^{n-k}-1}{2^n-1}\le2^{-2k}\) for \(i\ne i'\), so \(\mathrm{Var}(n_s)\le N2^{-k}\) and

\[\mathbb E\max_s\Big|\frac{2^kn_s}N-1\Big|\le\Big(\sum_{|s|=k}\frac{4^k}{N^2}N2^{-k}\Big)^{1/2}=2^kN^{-1/2}.\]

By Lemma 1, \(\|\frac1N\sum_{i\in A}\phi_i\|\le\lim_{n\to\mathcal U}\mathbb E\|\frac1N\sum_{i\in A}u_{\omega(i)}\|_{X_n}\le\frac{1+2^kN^{-1/2}}{P_k}\) for every \(k\). Let \(N\to\infty\), then \(k\to\infty\); as \(P_k\to\infty\), Lemma 3 applies.

So \(E\), hence \(W\), fails the DPP. \(\blacksquare\)

## 2. Part (b): the key lemma

Used: \(0<\eta_l\le1/4\), \(\Sigma=\sum\eta_l^2<\infty\). Let \(C_0=e^{5\Sigma}\), \(\epsilon_m=(5C_0\sum_{l>m}\eta_l^2)^{1/2}\); \(\epsilon_m\to0\).

**Lemma 4.** Let \(0\le x\in X_L\) with greedy measure \(\mu_x\), \(|s|=m<L\), \(V_s(x)>0\), \(\mu\in M_L\). Let \(\tau\) be the probability measure \(\tau(\{t\})=x(t)\mu_x(\{t\}|s)/V_s(x)\) on \([s]\), and \(D(t)=\mu(\{t\}|s)/\mu_x(\{t\}|s)\). Then (i) \(\int D^2d\tau\le C_0\); (ii) \(\int((D-1)_+)^2d\tau\le\epsilon_m^2\).

Proof. Let \(D_l(t)=\mu([t|l]|s)/\mu_x([t|l]|s)\), \(m\le l\le L\); \(D_m=1\), \(D_L=D\). Fix \(s'\supseteq s\), \(|s'|=l-1<L\), \(\tau([s'])>0\), \(\eta=\eta_l\). Let \(s'a\) be the child of \(s'\) favoured by \(\mu_x\) and \(s'b\) the other one: \(V_{s'a}(x)\ge V_{s'b}(x)\), \(\mu_x([s'a]|s')=\frac{1+\eta}2\), and \(\mu([s'a]|s')=\frac{1+\theta}2\) with \(|\theta|\le\eta\). So \(D_l=D_{l-1}(1+\zeta_a)\) on \([s'a]\), \(D_l=D_{l-1}(1+\zeta_b)\) on \([s'b]\), with \(\zeta_a=\frac{\theta-\eta}{1+\eta}\le0\le\zeta_b=\frac{\eta-\theta}{1-\eta}\) and

\[\tfrac{1+\eta}2\zeta_a+\tfrac{1-\eta}2\zeta_b=0,\qquad\tfrac{1+\eta}2\zeta_a^2+\tfrac{1-\eta}2\zeta_b^2=\tfrac{(\eta-\theta)^2}{1-\eta^2}\le\tfrac{4\eta^2}{1-\eta^2}\le5\eta^2.\]

By equality in (0.1), \(\tau([s'])=\mu_x([s']|s)V_{s'}(x)/V_s(x)\), so \(\tau([s'a]|s')=\frac{1+\eta}2\cdot\frac{V_{s'a}(x)}{V_{s'}(x)}\ge\frac{1+\eta}2\), since \(V_{s'}(x)\le\max(V_{s'0}(x),V_{s'1}(x))=V_{s'a}(x)\). Hence for *nondecreasing* \(G\) (its value on \([s'b]\) is the larger one)

\[\mathbb E_\tau[G(D_l)\,|\,[s']]\le\tfrac{1+\eta}2G(D_{l-1}(1+\zeta_a))+\tfrac{1-\eta}2G(D_{l-1}(1+\zeta_b)).\tag{2.1}\]

\(G(v)=v^2\): the right side is \(\le(1+5\eta_l^2)D_{l-1}^2\), so \(\int D_l^2d\tau\le\prod_{i>m}(1+5\eta_i^2)\le C_0\). \(G(v)=((v-1)_+)^2\): \(G(v+h)\le G(v)+G'(v)h+h^2\), so the right side is \(\le G(D_{l-1})+5\eta_l^2D_{l-1}^2\); integrate and sum over \(l\), with \(G(D_m)=0\) and (i). \(\square\)

**Corollary 5.** Let \(0\le x\in X_L\), \(|s|=m\le L\).
- **(K1)** If \(0\le f\le K\) on \([s]\), then \(V_s(fx)\le\int fx\,d\mu_x(\cdot|s)+K\epsilon_mV_s(x)\).
- **(K2)** If \(f\ge0\) on \(\Gamma_L\), then \(\|fx\|\le(C_0\|x\|\int f^2x\,d\mu_x)^{1/2}\).
- **(K3)** If \(y_1,y_2\ge0\), then \(V_s(y_1)+V_s(y_2)\le(1+2\epsilon_m)V_s(y_1+y_2)\).

Proof. The cases \(V_s(x)=0\) and \(m=L\) are trivial. Take \(\mu=\mu_{fx}\) in Lemma 4: \(V_s(fx)=\int fx\,d\mu(\cdot|s)=V_s(x)\int fD\,d\tau\le V_s(x)\big(\int f\,d\tau+\int f(D-1)_+d\tau\big)\), and Cauchy-Schwarz with (ii) gives (K1). For \(m=0\), \(\|fx\|=\|x\|\int fDd\tau\le\|x\|(C_0\int f^2d\tau)^{1/2}\), which is (K2). (K3): add (K1) for \(x=y_1+y_2\), \(f=y_i/x\) (0 where \(x=0\)), \(K=1\), \(i=1,2\). \(\square\)

## 3. Part (b): localisation over \(\beta\mathbb N\)

Let \(\Gamma=\bigsqcup_{L\ge1}\Gamma_L\). \(Y\) is the space of functions \(y\) on \(\Gamma\) with \(\|y\|=\sup_L\|y^L\|_{X_L}<\infty\), \(y^L=y|_{\Gamma_L}\). For an ultrafilter \(\omega\in\beta\mathbb N\) let \(\|y\|_\omega=\lim_{L\to\omega}\|y^L\|_{X_L}\le\|y\|\); this is continuous in \(\omega\). The clopen subsets of \(\beta\mathbb N\) are \(\hat B=\{\omega:B\in\omega\}\), \(B\subset\mathbb N\).

**(3.1)** For \(\phi\in Y^*\) let \(\nu_\phi(\hat B)=\sup\{\phi(y):\|y\|\le1,\ y=0\text{ off }\bigcup_{L\in B}\Gamma_L\}\). If \(y,y'\) live over disjoint sets \(B,B'\), then \(\|y+y'\|=\max(\|y\|,\|y'\|)\); so this is finitely additive and extends to a regular Borel measure \(\nu_\phi\ge0\) on \(\beta\mathbb N\) of mass \(\|\phi\|\). Moreover \(|\phi(y)|\le\int\|y\|_\omega d\nu_\phi(\omega)\) for \(y\in Y\).

Proof of the last claim: split \(\mathbb N\) into finitely many \(B_i\) with \(c_i\le\|y^L\|\le c_i+\epsilon\) on \(B_i\); then \(|\phi(y)|\le\sum_i(c_i+\epsilon)\nu_\phi(\hat B_i)\le\int\|y\|_\omega d\nu_\phi+\epsilon\|\phi\|\). \(\square\)

**(3.2)** If \(\mu^L\in M_L\) (\(L\ge1\)), \(A\subset\Gamma\), \(\omega\in\beta\mathbb N\), then \(y\mapsto\lim_{L\to\omega}\int_{A\cap\Gamma_L}y\,d\mu^L\) is in \(Y^*\), with norm \(\le1\).

**Lemma 6.** Let \(\phi_j\to0\) weakly in \(Y^*\), \(\|\phi_j\|\le1\), \(\nu_j=\nu_{\phi_j}\), \(\nu=\sum_j2^{-j}\nu_j\). For every \(\epsilon>0\) there is \(\kappa>0\) such that \(\nu(B)<\kappa\) implies \(\nu_j(B)\le\epsilon\) for all \(j\) (\(B\) Borel).

Proof. (α) *If \(B_n\subset\mathbb N\) are disjoint, then \(\sup_j\nu_j(\hat B_n)\to0\).* If not, then, since \(\sum_n\nu_j(\hat B_n)\le1\) for each \(j\), after relabelling there are \(\epsilon>0\) and \(j_1<j_2<\dots\) with \(\nu_{j_n}(\hat B_n)>\epsilon\). Take \(y_n\), \(\|y_n\|\le1\), supported over \(B_n\), \(\phi_{j_n}(y_n)>\epsilon\). \(S:\ell_\infty\to Y\), \(Sa=\sum a_ny_n\) (disjoint supports) has norm \(\le1\). Let \(R:\ell_\infty^*\to c_0^*=\ell_1\) be the restriction. \(RS^*\phi_{j_n}\to0\) weakly in \(\ell_1\), so in norm (Schur), but its \(n\)-th coordinate is \(\phi_{j_n}(y_n)>\epsilon\). Contradiction.

(β) *If \(V_1\subset V_2\subset\dots\) are clopen, \(U=\bigcup V_k\), then \(\sup_j\nu_j(U\setminus V_k)\to0\).* If not, there is \(\epsilon>0\) with \(\sup_j\nu_j(U\setminus V_k)>\epsilon\) for all \(k\); choose inductively \(j_i\) and \(k_{i+1}>k_i\) with \(\nu_{j_i}(V_{k_{i+1}}\setminus V_{k_i})>\epsilon\). These clopen sets are disjoint, against (α).

(γ) If the lemma fails for \(\epsilon\), then by regularity (compact \(F\subset B\subset O\) open, and a clopen set between \(F\) and \(O\)) there are clopen \(B_k\) with \(\nu(B_k)<2^{-k}\), \(\sup_j\nu_j(B_k)>\epsilon\). Let \(U_n=\bigcup_{k\ge n}B_k\). By (β) there are clopen \(H_n\subset U_n\) with \(\sup_j\nu_j(U_n\setminus H_n)\le2^{-n-1}\epsilon\). Let \(Q_n=H_1\cap\dots\cap H_n\). As \(U_n\setminus Q_n\subset\bigcup_{i\le n}(U_i\setminus H_i)\), \(\sup_j\nu_j(Q_n)>\epsilon-\epsilon/2=\epsilon/2\) for all \(n\); but for fixed \(j\), \(\nu_j(Q_n)\le2^j\nu(U_n)\le2^{j+1-n}\to0\). So we can choose \(n_1<n_2<\dots\) and \(j_i\) with \(\nu_{j_i}(Q_{n_i})>\epsilon/2\), \(\nu_{j_i}(Q_{n_{i+1}})<\epsilon/4\). The disjoint clopen sets \(Q_{n_i}\setminus Q_{n_{i+1}}\) contradict (α). \(\square\)

## 4. Part (b): weakly null sequences are uniformly integrable in every fibre

**Proposition 7.** Let \(x_j\to0\) weakly in \(Y\), \(\|x_j\|\le1\), \(x=1+\sum_j2^{-j}|x_j|\) (so \(\|x\|\le2\), \(|x_j|\le2^jx\)). Then for every \(\omega\in\beta\mathbb N\): \(e_K(\omega):=\sup_j\|(|x_j|-Kx)_+\|_\omega\to0\) as \(K\to\infty\).

Proof. If \(\omega\) is principal, then \(\|x_j\|_\omega\to0\) (finite dimension) and \((|x_j|-Kx)_+=0\) for \(K\ge2^j\), so the claim is clear. Let \(\omega\) be free, so that \(L\to\infty\) along \(\omega\), and suppose \(e_K(\omega)>\delta_1\) for all \(K\), where \(0<\delta_1\le1\).

*Step 1 (disjoint pieces).* Let \(K_0=1\); choose inductively \(j_i\) with \(\|(|x_{j_i}|-K_{i-1}x)_+\|_\omega>\delta_1\) and put \(K_i=2^{j_i+i+2}/\delta_1\). Since \((|x_j|-Kx)_+=0\) for \(K\ge2^j\), we have \(2^{j_{i+1}}>K_i\ge2^{j_i}\), so \(j_1<j_2<\dots\). Let \(A_i'=\{|x_{j_i}|>K_{i-1}x\}\subset\Gamma\), \(A_i=A_i'\setminus\bigcup_{h>i}A_h'\) (disjoint). On \(A_h'\), \(h>i\): \(|x_{j_i}|\le2^{j_i}x\le2^{j_i}K_{h-1}^{-1}|x_{j_h}|\le2^{-h-1}\delta_1|x_{j_h}|\). Summing over \(h>i\), \(\|x_{j_i}1_{A_i'\setminus A_i}\|\le\delta_1/4\), so \(y_i:=x_{j_i}\) satisfies \(\|y_i1_{A_i}\|_\omega\ge\frac34\delta_1\).

*Step 2 (the norming measures converge on the tree).* Choose \(\mu_i^L\in M_L\) with \(\int_{A_i\cap\Gamma_L}|y_i|d\mu_i^L=\|(y_i1_{A_i})^L\|\). Let \(q_i(s)=\lim_{L\to\omega}\mu_i^L([s])\). Passing to a subsequence, \(q_i(s)\to q(s)\) for all finite 0-1 sequences \(s\). Clearly \(q(\emptyset)=1\), \(q(s0)+q(s1)=q(s)\), \(q(s0),q(s1)\in[\frac{1-\eta_{|s|+1}}2q(s),\frac{1+\eta_{|s|+1}}2q(s)]\); so \(q(s)>0\), and for every \(L\) the numbers \(q(s)\), \(|s|\le L\), are the values \(\mu([s])\) of a measure in \(M_L\). Fix \(m_1<m_2<\dots\) with \(\sum\epsilon_{m_i}\le1\). Passing to a further subsequence, \(q_i(s)<2q(s)\) for \(|s|\le m_i\).

*Step 3 (claim).* For \(0\le y\in Y\) and all \(n\): \(\sum_{i=1}^n\lim_{L\to\omega}\int_{A_i\cap\Gamma_L}y\,d\mu_i^L\le6\|y\|_\omega\).

The set of \(L>m_n\) with \(\mu_i^L([s])\le2q(s)\) for all \(i\le n\), \(|s|=m_i\), is in \(\omega\), because \(q_i(s)<2q(s)\). Fix such \(L\) and work on \(\Gamma_L\). Let \(z_i=y\sum_{h=i}^n1_{A_h}\), \(z_{n+1}=0\), \(S_i=\sum_{|s|=m_i}q(s)V_s(z_i)\), \(S_{n+1}=0\). By (0.1), \(S_i\le\|z_i\|\le\|y\|\) and \(\sum_{|s|=m_i}q(s)V_s(z_{i+1})\ge S_{i+1}\). As \(z_i=y1_{A_i}+z_{i+1}\), (K3) gives

\[\sum_{|s|=m_i}q(s)V_s(y1_{A_i})\le(1+2\epsilon_{m_i})S_i-S_{i+1}.\]

Therefore \(\sum_{i\le n}\int_{A_i}y\,d\mu_i^L\le\sum_{i\le n}\sum_{|s|=m_i}\mu_i^L([s])V_s(y1_{A_i})\le2\big(S_1+\sum_i2\epsilon_{m_i}S_i\big)\le6\|y\|_{X_L}\). Let \(L\to\omega\).

*Step 4 (gliding hump).* Let \(c_{ih}=\lim_{L\to\omega}\int_{A_i\cap\Gamma_L}|y_h|d\mu_i^L\). Then \(\sum_ic_{ih}\le6\) for all \(h\) and \(c_{hh}\ge\frac34\delta_1\). Passing to a subsequence (same for both indices), \(c_{ih}\to c_i\) as \(h\to\infty\) for all \(i\); \(\sum c_i\le6\), so \(c_i\to0\). Choose \(i_1<i_2<\dots\) such that for \(p<r\): \(c_{i_r}\le2^{-r-4}\delta_1\), \(c_{i_ri_p}\le2^{-r-3}\delta_1\), \(c_{i_pi_r}\le c_{i_p}+2^{-p-4}\delta_1\le2^{-p-3}\delta_1\) (also require \(c_{i_1}\le2^{-5}\delta_1\)). Then \(\sum_{p\ne r}c_{i_pi_r}\le\delta_1/8\) for all \(r\). Let \(\sigma:\Gamma\to\{\pm1\}\) with \(\sigma y_{i_r}=|y_{i_r}|\) on \(A_{i_r}\) for all \(r\), and \(\Phi_n(y)=\sum_{r\le n}\lim_{L\to\omega}\int_{A_{i_r}\cap\Gamma_L}\sigma y\,d\mu_{i_r}^L\). By Step 3, \(\|\Phi_n\|_{Y^*}\le6\), and \(\Phi_n(y_{i_r})\ge\frac34\delta_1-\frac18\delta_1>\frac12\delta_1\) for \(r\le n\). A weak* cluster point \(\Phi\in Y^*\) has \(\Phi(y_{i_r})\ge\frac12\delta_1\) for all \(r\), although \((y_{i_r})_r\) is a subsequence of the weakly null sequence \((x_j)\). Contradiction. \(\square\)

## 5. Part (b): Riesz products, end of the proof

Suppose \(Y\) fails the DPP. After passing to a subsequence, changing signs and scaling: \(x_j\to0\) weakly in \(Y\), \(\phi_j\to0\) weakly in \(Y^*\), \(\|x_j\|,\|\phi_j\|\le1\), \(\phi_j(x_j)\ge\delta\) for all \(j\), \(0<\delta\le1\). Let \(x,e_K\) be as in Proposition 7, \(\nu_j,\nu\) as in Lemma 6.

**Constants.** \(\epsilon_0=\delta/16\); \(\kappa\) from Lemma 6 for \(\epsilon_0\). The Borel functions \(e_K\) decrease to 0 everywhere on \(\beta\mathbb N\), so there is \(K_1\ge1\) with \(\nu(e_{K_1}>\epsilon_0)<\kappa/3\). Let \(\epsilon_1=\min(\epsilon_0/3,\ \epsilon_0^2/(8C_0K_1))\) and take \(K\ge K_1\) with \(\nu(e_K>\epsilon_1)<\kappa/3\). Let \(m_1<m_2<\dots\) with \(\epsilon_{m_k}\le4^{-k}\).

**Notation.** \(\mu_x^L\) is the greedy measure of \(x^L\); \(\tau^L=x^L\mu_x^L\), a measure on \(\Gamma_L\) of mass \(\|x^L\|\le2\) charging every point (\(x\ge1\)). A function on \(\Gamma\) is *simple* over a finite partition \(\mathcal A\) of \(\Gamma\) if it is constant on \(A\cap\Gamma_L\) for all \(A\in\mathcal A\), \(L\ge1\). \(\mathcal F_m\) is the partition of \(\Gamma\) into at most \(2^m\) classes, where \(t\in\Gamma_L\) is classified by \(t|m\) if \(L\ge m\) and by \((t,0,\dots,0)\in\{0,1\}^m\) if \(L<m\). (For \(L\le m\) it separates the points of \(\Gamma_L\).)

**Lemma 8.** For every finite partition \(\mathcal A\) of \(\Gamma\) and every \(j_0\) there are \(j>j_0\) and \(f:\Gamma\to[-K,K]\) such that (1) \(f\) is simple over some finite partition; (2) \(\int_{A\cap\Gamma_L}f\,d\tau^L=0\) for all \(A\in\mathcal A\), \(L\ge1\); (3) \(\phi_j(fx)\ge\delta/2\).

Proof. Let \(\gamma_j^L=\sum_{A\in\mathcal A}|\int_{A\cap\Gamma_L}x_j\,d\mu_x^L|\) and \(\hat\gamma_j(\omega)=\lim_{L\to\omega}\gamma_j^L\). By (3.2) and \(x_j\to0\) weakly, \(\hat\gamma_j(\omega)\to0\) for *every* \(\omega\). So there is \(j>j_0\) with \(\nu(\hat\gamma_j>\epsilon_1)<\kappa/3\); fix it. Let \(g=x_j/x\) and \(\hat g=\mathrm{sgn}(g)\,\epsilon_1\lfloor\min(|g|,K)/\epsilon_1\rfloor\): finitely many values, sign of \(g\), \(|\hat g|\le\min(|g|,K)\), \(|g-\hat g|\le(|g|-K)_++\epsilon_1\).

On \(A\cap\Gamma_L\) let \(a^\pm=\int_{A\cap\Gamma_L}\hat g_\pm d\tau^L\) (\(\hat g_\pm\) = positive/negative part), choose \(c^\pm\in[0,1]\) with \(c^+a^+=c^-a^-=\min(a^+,a^-)\), and put \(f=c^+\hat g_+-c^-\hat g_-\). Then (1) and (2) hold, \(|f|\le|\hat g|\le\min(|g|,K)\), and \(f\) has the sign of \(g\); so \(|x_j-fx|\le|x_j|\).

Let \(v=|\hat g-f|\), \(h=(|x_j|-Kx)_+\). Then \(\int_{A\cap\Gamma_L}v\,d\tau^L=|a^+-a^-|=|\int_{A\cap\Gamma_L}\hat g\,d\tau^L|\le|\int_{A\cap\Gamma_L}x_jd\mu_x^L|+\int_{A\cap\Gamma_L}|g-\hat g|d\tau^L\). Summing over \(A\): \(\int_{\Gamma_L}v\,d\tau^L\le\gamma_j^L+\|h^L\|+2\epsilon_1\). Since \(v\le|g|\), we have \(v\le(|g|-K_1)_++\min(v,K_1)\), and (K2) gives \(\|(\min(v,K_1)x)^L\|\le(2C_0K_1\int v\,d\tau^L)^{1/2}\). Altogether

\[\|(x_j-fx)^L\|\le\|h^L\|+2\epsilon_1+\|(|x_j|-K_1x)_+^L\|+\big(2C_0K_1(\gamma_j^L+\|h^L\|+2\epsilon_1)\big)^{1/2}.\]

Let \(L\to\omega\). If \(\omega\in G:=\{e_{K_1}\le\epsilon_0,\ e_K\le\epsilon_1,\ \hat\gamma_j\le\epsilon_1\}\), then \(\|x_j-fx\|_\omega\le3\epsilon_1+\epsilon_0+(8C_0K_1\epsilon_1)^{1/2}\le3\epsilon_0\). For all \(\omega\), \(\|x_j-fx\|_\omega\le\|x_j\|\le1\). As \(\nu(G^c)<\kappa\), \(\nu_j(G^c)\le\epsilon_0\). By (3.1), \(|\phi_j(x_j-fx)|\le3\epsilon_0+\epsilon_0=\delta/4\), which gives (3). \(\square\)

**Construction.** Inductively: \(\mathcal A_k\) is a finite partition refining \(\mathcal F_{m_k}\) over which \(f_1,\dots,f_{k-1}\) are simple; Lemma 8 for \(\mathcal A_k\) gives \(j_k>j_{k-1}\) and \(f_k\).

**Riesz products.** For signs \(\varepsilon=(\varepsilon_1,\dots,\varepsilon_N)\) let \(R_n=\prod_{k\le n}(1+\varepsilon_kf_k/K)\), so \(0\le R_n\le2^n\). *Claim:* \(\|R_nx\|\le\|R_{n-1}x\|+2^n\epsilon_{m_n}\|x\|\).

On \(\Gamma_L\) with \(L\le m_n\), the sets \(A\cap\Gamma_L\), \(A\in\mathcal A_n\), have at most one point, so \(f_n=0\) there by (2), and \(R_n=R_{n-1}\). Let \(L>m_n\), \(|s|=m_n\). On \(\Gamma_L\) the set \([s]\) is a union of sets \(A\cap\Gamma_L\), \(A\in\mathcal A_n\), on each of which \(R_{n-1}\) is constant. By (2), \(\int_{[s]}R_nx\,d\mu_x^L=\int_{[s]}R_{n-1}(1+\varepsilon_nf_n/K)d\tau^L=\int_{[s]}R_{n-1}x\,d\mu_x^L\). So by (K1) and (0.1)

\[V_s(R_nx)\le\int R_{n-1}x\,d\mu_x^L(\cdot|s)+2^n\epsilon_{m_n}V_s(x)\le V_s(R_{n-1}x)+2^n\epsilon_{m_n}V_s(x),\]

and (0.2) gives the claim. Hence \(\|R_Nx\|\le\|x\|(1+\sum_n2^n4^{-n})\le2\|x\|\le4\) for all \(N\) and all signs.

**Conclusion.** Let \(a_1,\dots,a_N\ge0\) and average over independent random signs. Since \(\mathbb E[\varepsilon_kR_N]=f_k/K\) pointwise,

\[4\max_\varepsilon\Big\|\sum_ka_k\varepsilon_k\phi_{j_k}\Big\|\ge\mathbb E_\varepsilon\Big\langle\sum_ka_k\varepsilon_k\phi_{j_k},R_Nx\Big\rangle=\frac1K\sum_ka_k\phi_{j_k}(f_kx)\ge\frac\delta{2K}\sum_ka_k.\tag{5.1}\]

\(K\) does not depend on \(N\) or \((a_k)\). But \(\phi_{j_k}\to0\) weakly: on the weak* compact unit ball \(\mathbb B\) of \(Y^{**}\) the continuous functions \(F_k(\Psi)=|\Psi(\phi_{j_k})|\le1\) tend to 0 pointwise, hence weakly in \(C(\mathbb B)\) (Riesz, dominated convergence), and by Mazur some convex combination has \(\sup_{\mathbb B}\sum_ka_kF_k<\delta/(8K)\). Then \(\|\sum_ka_k\varepsilon_k\phi_{j_k}\|<\delta/(8K)\) for all signs, contradicting (5.1). So \(Y\) has the DPP. \(\blacksquare\)

## 6. Remarks

- Where the hypotheses enter: (a) uses \(\eta_l\le1/4\) and \(\sum\eta_l=\infty\) (through \(P_k\to\infty\)), not \(\sum\eta_l^2<\infty\). (b) uses \(\eta_l\le1/4\) and \(\sum\eta_l^2<\infty\) (through \(\epsilon_m\to0\)), not \(\sum\eta_l=\infty\).
- With \(\eta_l=0\), sections 3-5 prove that l_infinity-sums of finite dimensional l_1-spaces have the DPP.
- Standard facts used without proof: Schur's theorem for l_1, Mazur's theorem, Riesz representation, dominated convergence, weak* compactness of dual balls, ultrafilter limits and the clopen base of beta N.
