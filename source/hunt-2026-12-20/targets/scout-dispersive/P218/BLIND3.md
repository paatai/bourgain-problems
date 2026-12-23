<!-- Blind reconstruction for P218 part 3. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-65e4f1fb-984a-5b4a-a6f8-c79db96c1776) that saw only
the statement, not our proof; final message of 12:44 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# Lattice NLS: complete proof of (i), (ii), (iii)

**Started:** `Tue Dec 22 12:25:55 PM UTC 2026`. **Finished:** `Tue Dec 22 12:41:07 PM UTC 2026`.

**Outcome.** The theorem is true as stated, and all three parts are proved below. I worked only from your text: I did not open the repository, search the web, start other agents, or commit anything. The experiments in Section 10 are a sanity check and are not used in the proof.

---

## 0. Conventions and idea

\(\mathbb N=\{1,2,\dots\}\), \(\beta:=2d+1\), and \([x]:=1+|x|\) for \(x\in\mathbb Z^d\).

- Enlarging \(A_0\) or \(\tau_r\) weakens the hypotheses, so assume \(A_0\ge0\), \(\tau_r\ge0\). \(M,N\ge1\) may be real.
- \(\langle u,\psi_n\rangle=\sum_xu(x)\psi_n(x)\), since \(\psi_n\) is real. Since \(\|\psi_n\|_{\ell^2}=1\), \(|\psi_n(x)|\le1\). Also \(|E_n|\le\|H\|\).
- A solution of (NLS) is a \(u\in C^1(\mathbb R;\ell^2(\mathbb Z^d))\) satisfying the equation. For each \(u(0)\in\ell^2\) there is exactly one, because the right-hand side is locally Lipschitz on \(\ell^2\) (note \(\|\cdot\|_\infty\le\|\cdot\|_2\)) and \(\|u(t)\|_2\) is conserved.
- Summing (P2) over the shells \(|x_n-y|=j\), \(j=0,1,2,\dots\), gives for every \(\epsilon>0\)

\[\sum_ne^{-\epsilon|x_n-y|}\le C_\epsilon\,[y]^{\beta}\qquad\text{for all }y\in\mathbb Z^d.\tag{0.1}\]

- For \(b\ge0,\epsilon>0\), \((1+S)^be^{-\epsilon S}\) is bounded on \([0,\infty)\). I use this silently ("absorb a power").

**Idea.** In the coordinates \(c_n=\langle u,\psi_n\rangle\) I construct a polynomial change of variables \(c=\Phi(z)\) after which \(\dot z_n=-i\Omega_n(z)z_n+(\text{very small})\), with \(\Omega_n(z)\) real and depending only on the moduli \(|z_l|\). A small divisor costs a power of the *largest* centre involved. The coefficients decay exponentially in the *diameter* of the set of centres involved, so this is no worse than a power of the *smallest* centre. Every monomial has at least three factors: one carries the weight of the output, and another pays for the power.

---

## 1. Kernels

For \(\mathbf n=(n_0,\dots,n_q)\in\mathbb N^{q+1}\) put \(D(\mathbf n)=\max_{i,j}|x_{n_i}-x_{n_j}|\) and \(\sigma(\mathbf n)=1+\min_i|x_{n_i}|\). Then

\[\sigma(\mathbf n)\le[x_{n_i}]\le\sigma(\mathbf n)\,(1+D(\mathbf n))\qquad(0\le i\le q).\tag{1.1}\]

**Definition.** A *kernel of degree* \(q\ge1\) is a function \(g:\mathbb N^{q+1}\to\mathbb R\) (real-valued!). For \(A\ge0\), \(\mathcal K_q(A)\) is the set of kernels of degree \(q\) such that **for every** \(\nu\in(0,\mu)\) there is \(C_{g,\nu}\) with

\[|g(\mathbf n)|\le C_{g,\nu}\,\sigma(\mathbf n)^A\,e^{-\nu D(\mathbf n)}\qquad\text{for all }\mathbf n.\tag{1.2}\]

\(n_0\) is the output, \(n_1,\dots,n_q\) are the inputs. \(\mathcal K_q(A)\) is a real vector space, increases with \(A\), and is invariant under permutations of the indices and under multiplication by bounded real functions. The identity kernel \(\delta_{n_0n_1}\) is in \(\mathcal K_1(0)\), because \(D=0\) where it does not vanish.

**Lemma 1 (interaction).** \(V(n_0,\dots,n_{2p+1}):=\sum_{y\in\mathbb Z^d}\prod_{j=0}^{2p+1}\psi_{n_j}(y)\) is a kernel in \(\mathcal K_{2p+1}((2p+2)A_0)\).

*Proof.* The series converges absolutely (two factors are in \(\ell^2\), the others are bounded by 1) and is real. Let \(\nu\in(0,\mu)\), \(\epsilon=(\mu-\nu)/4\), \(\mu_1=\nu+2\epsilon<\mu\), \(\Sigma(y)=\sum_j|y-x_{n_j}|\). By the triangle inequality \(\Sigma(y)\ge D\), and \(\Sigma(y)\ge|y-x_{n_0}|\). Hence \(\mu_1\Sigma(y)\ge(\nu+\epsilon)D+\epsilon|y-x_{n_0}|\). By (P3) and (1.1),

\[|V|\le C\prod_j[x_{n_j}]^{A_0}\sum_ye^{-\mu_1\Sigma(y)}\le C'\big(\sigma(1+D)\big)^{(2p+2)A_0}e^{-(\nu+\epsilon)D}\le C''\sigma^{(2p+2)A_0}e^{-\nu D}.\quad\blacksquare\]

**Lemma 2 (small divisors).** Write kernels of degree \(2r-1\) as \(g(n;\mathbf k;\mathbf l)\), \(\mathbf k\in\mathbb N^r\), \(\mathbf l\in\mathbb N^{r-1}\), and let

\[\Delta(n;\mathbf k;\mathbf l)=E_{k_1}+\dots+E_{k_r}-E_{l_1}-\dots-E_{l_{r-1}}-E_n.\]

Call \((n;\mathbf k;\mathbf l)\) *resonant* if \(\{k_1,\dots,k_r\}=\{n,l_1,\dots,l_{r-1}\}\) as multisets. If \(g\in\mathcal K_{2r-1}(A)\) vanishes at all resonant indices, then \(g/\Delta\) (\(:=0\) at resonant indices) is in \(\mathcal K_{2r-1}(A+\tau_r)\).

*Proof.* At a non-resonant index, (P4) for the \(r\)-tuples \(\mathbf k\) and \((n,\mathbf l)\) together with (1.1) gives \(|\Delta|^{-1}\le\gamma_r^{-1}\sigma^{\tau_r}(1+D)^{\tau_r}\). Given \(\nu<\mu\), use (1.2) for \(g\) with \(\nu'=(\nu+\mu)/2\) and absorb \((1+D)^{\tau_r}\) in \(e^{-(\nu'-\nu)D}\). \(\blacksquare\)

**Lemma 3 (composition).** Let \(g\in\mathcal K_q(A)\), \(h_j\in\mathcal K_{q_j}(A_j)\), \(1\le j\le q\). For \(n\in\mathbb N\), \(\mathbf i_j\in\mathbb N^{q_j}\) put

\[f(n,\mathbf i_1,\dots,\mathbf i_q)=\sum_{m_1,\dots,m_q\in\mathbb N}g(n,m_1,\dots,m_q)\prod_{j=1}^qh_j(m_j,\mathbf i_j).\]

The series converges absolutely, and \(f\in\mathcal K_{q_1+\dots+q_q}(A+A_1+\dots+A_q+q\beta)\).

*Proof.* Let \(\nu\in(0,\mu)\), \(\eta=(\mu-\nu)/4\), \(\nu'=\nu+2\eta<\mu\). Fix \(n,\mathbf i_1,\dots,\mathbf i_q\). Let \(T\) be the set of their centres, and choose \(y\in T\) with \(|y|=\min_{x\in T}|x|\); it does not depend on the \(m_j\). For given \(m_1,\dots,m_q\) put

\[D_0=D(n,m_1,\dots,m_q),\quad D_j=D(m_j,\mathbf i_j),\quad S=D_0+D_1+\dots+D_q,\quad T^+=T\cup\{x_{m_1},\dots,x_{m_q}\}.\]

The centres of \((n,m_1,\dots,m_q)\) form a set of diameter \(D_0\). Those of \((m_j,\mathbf i_j)\) form a set of diameter \(D_j\) that meets the first one in \(x_{m_j}\). Hence \(\operatorname{diam}T^+\le S\), and \([x]\le[y](1+S)\) for \(x\in T^+\). With \(A'=A+\sum_jA_j\), (1.2) at rate \(\nu'\) gives

\[|g(n,m_1,\dots,m_q)|\prod_j|h_j(m_j,\mathbf i_j)|\le C\big([y](1+S)\big)^{A'}e^{-\nu'S}\le C'[y]^{A'}e^{-(\nu+\eta)S}.\]

Now \(S\ge D(n,\mathbf i_1,\dots,\mathbf i_q)\), and \(S\ge|x_{m_j}-y|\) for each \(j\). So

\[e^{-(\nu+\eta)S}\le e^{-\nu D(n,\mathbf i_1,\dots,\mathbf i_q)}\prod_{j=1}^qe^{-(\eta/q)|x_{m_j}-y|}.\]

Summing over \(m_1,\dots,m_q\) with (0.1) gives \(C''[y]^{A'+q\beta}e^{-\nu D(n,\mathbf i_1,\dots,\mathbf i_q)}\), and \([y]=\sigma(n,\mathbf i_1,\dots,\mathbf i_q)\). \(\blacksquare\)

**Lemma 4 (weighted bound).** Let \(q\ge2\), \(g\in\mathcal K_q(A)\), and let \(w\) satisfy (W) with \(0<a<\mu\), \(s\ge A+\beta\). There is \(C\), depending only on \(H,g,a,C_0,c_0\), such that for all non-negative sequences \(y^1,\dots,y^q\)

\[\sum_nw(x_n)\sum_{n_1,\dots,n_q}|g(n,n_1,\dots,n_q)|\,y^1_{n_1}\cdots y^q_{n_q}\le C\prod_{j=1}^q\sum_mw(x_m)y^j_m.\]

*Proof.* Let \(\epsilon=(\mu-a)/2\), \(\nu=a+\epsilon<\mu\). Since \(D\ge|x_n-x_{n_1}|\) and \(D\ge|x_n-x_{n_2}|\),

\[w(x_n)|g(n,n_1,\dots,n_q)|\le C_0w(x_{n_1})e^{a|x_n-x_{n_1}|}\,C_{g,\nu}[x_{n_2}]^Ae^{-(a+\epsilon)D}\le C\,w(x_{n_1})[x_{n_2}]^Ae^{-\epsilon|x_n-x_{n_2}|}.\]

By (0.1) the sum over \(n\) is at most \(C'w(x_{n_1})[x_{n_2}]^{A+\beta}\le C'c_0^{-1}w(x_{n_1})w(x_{n_2})\). Multiply by \(y^1_{n_1}\cdots y^q_{n_q}\), sum, and use \(w\ge1\) for the remaining factors. \(\blacksquare\)

---

## 2. Polynomial maps on \(X_w\)

\(X_w\) is the Banach space of complex sequences with \(|||c|||_w=\sum_nw(x_n)|c_n|<\infty\). As \(w\ge1\), \(X_w\subset\ell^1(\mathbb N)\subset\ell^2(\mathbb N)\) continuously. Conjugation is an isometry of \(X_w\). Derivatives are taken with \(X_w\) regarded as a real Banach space.

For \(r\ge1\), \(A\ge0\) let \(\mathcal P_r(A)\) be the set of maps

\[G(z)_n=\sum_{\mathbf k\in\mathbb N^r,\,\mathbf l\in\mathbb N^{r-1}}g(n;\mathbf k;\mathbf l)\,z_{k_1}\cdots z_{k_r}\,\bar z_{l_1}\cdots\bar z_{l_{r-1}},\qquad g\in\mathcal K_{2r-1}(A).\tag{2.1}\]

*For the rest of this section let \(r\ge2\), and let \(w\) satisfy (W) with \(0<a<\mu\), \(s\ge A+\beta\).* By Lemma 4 the series (2.1), with independent sequences in its \(2r-1\) slots, converges absolutely and defines a bounded \((2r-1)\)-linear map \(X_w^{2r-1}\to X_w\). So \(G\) is smooth. \(DG(z)[v]\) is the sum of the \(2r-1\) terms in which one factor \(z_{k_i}\) is replaced by \(v_{k_i}\), or one factor \(\bar z_{l_i}\) by \(\bar v_{l_i}\), and

\[|||G(z)|||_w\le C|||z|||_w^{2r-1},\qquad|||DG(z)[v]|||_w\le C|||z|||_w^{2r-2}|||v|||_w.\tag{2.2}\]

For a bounded real sequence \(\theta\) write \(\theta z=(\theta_nz_n)_n\). Taking \(v=-i\theta z\) and multiplying by \(i\), a factor \(z_k\) becomes \(\theta_kz_k\), and a factor \(\bar z_l\) becomes \(i\,\overline{(-i\theta_lz_l)}=-\theta_l\bar z_l\). Hence

\[\big(iDG(z)[-i\theta z]\big)_n=\sum_{\mathbf k,\mathbf l}g(n;\mathbf k;\mathbf l)\Big(\sum_{i=1}^r\theta_{k_i}-\sum_{i=1}^{r-1}\theta_{l_i}\Big)z_{k_1}\cdots z_{k_r}\bar z_{l_1}\cdots\bar z_{l_{r-1}}.\tag{2.3}\]

For \(G(z)=z\) this reads \(iDG(z)[-i\theta z]=\theta z\).

**Resonant part.** Write \(g=g^{\rm res}+g^{\rm nr}\), where \(g^{\rm res}=g\) at resonant indices and \(0\) elsewhere. At a resonant index the monomial equals \(z_n|z_{l_1}|^2\cdots|z_{l_{r-1}}|^2\). So the map with kernel \(g^{\rm res}\) is

\[G^{\rm res}(z)_n=\omega_n(z)z_n,\quad\omega_n(z)=\sum_{\mathbf l\in\mathbb N^{r-1}}\kappa(n;\mathbf l)|z_{l_1}|^2\cdots|z_{l_{r-1}}|^2,\quad\kappa(n;\mathbf l)=\sum_{\mathbf k:\,(n;\mathbf k;\mathbf l)\text{ resonant}}g(n;\mathbf k;\mathbf l).\tag{2.4}\]

The last sum has at most \(r!\) terms. **\(\omega_n(z)\) is real and depends only on the moduli \(|z_l|\).**

**Lemma 5.** If \(|||z|||_w,|||\zeta|||_w\le\eta\), then

\[\sup_n|\omega_n(z)|\le C\eta^{2r-2},\qquad\sup_n|\omega_n(z)-\omega_n(\zeta)|\le C\eta^{2r-3}\sum_lw(x_l)\big||z_l|-|\zeta_l|\big|.\]

*Proof.* By (1.2) and (1.1), \(|\kappa(n;\mathbf l)|\le C[x_{l_1}]^A\le C'w(x_{l_1})\), uniformly in \(n\). Put \(P_l=|z_l|^2\), \(Q_l=|\zeta_l|^2\). Since \(|z_l|,|\zeta_l|\le\eta\), we have \(\sum_lw(x_l)P_l\le\eta^2\), \(\sum_lw(x_l)Q_l\le\eta^2\) and \(\sum_lw(x_l)|P_l-Q_l|\le2\eta\sum_lw(x_l)\big||z_l|-|\zeta_l|\big|\). The first claim follows by summation, the second by telescoping \(P_{l_1}\cdots P_{l_{r-1}}-Q_{l_1}\cdots Q_{l_{r-1}}\). \(\blacksquare\)

---

## 3. The equation in eigenfunction coordinates

For \(u\in\ell^2(\mathbb Z^d)\) let \(c_n=\langle u,\psi_n\rangle\). Then \(u=\sum_nc_n\psi_n\) and \(|||u|||_w=|||c|||_w\). For \(c^1,\dots,c^{2p+1}\in\ell^1(\mathbb N)\) put

\[\mathbf F(c^1,\dots,c^{2p+1})_n=\sum_{m_1,\dots,m_{2p+1}}V(n,m_1,\dots,m_{2p+1})\,c^1_{m_1}\cdots c^{p+1}_{m_{p+1}}\,\overline{c^{p+2}_{m_{p+2}}}\cdots\overline{c^{2p+1}_{m_{2p+1}}},\]

and \(F(c)=\mathbf F(c,\dots,c)\). If \(c\in\ell^1\), expanding \(|u|^{2p}u=u^{p+1}\bar u^p\) gives \(\langle|u|^{2p}u,\psi_n\rangle=F(c)_n\). The sums may be interchanged because \(\sum_y|\psi_n(y)|\prod_j|\psi_{m_j}(y)|\le1\) and \(c\in\ell^1\). So \(F\in\mathcal P_{p+1}((2p+2)A_0)\) by Lemma 1, and (NLS) becomes

\[i\dot c=Ec+\lambda F(c),\qquad(Ec)_n=E_nc_n.\tag{3.1}\]

Let \(w\) satisfy (W) with \(0<a<\mu\), \(s\ge(2p+2)A_0+\beta\). The right side of (3.1) is Lipschitz on bounded sets of \(X_w\). So for \(c(0)\in X_w\) there is a maximal solution \(c\in C^1(I;X_w)\), and \(|||c(t)|||_w\) is unbounded near every finite endpoint of \(I\). Since \(X_w\subset\ell^2\), uniqueness in \(\ell^2\) shows that \(c(t)\) is the coefficient sequence of \(u(t)\) for \(t\in I\).

---

## 4. The normal form

Let \(B_0=0\). For \(k\ge1\) let \(b_k\) be the maximum of the numbers

- \((2p+2)A_0+\sum_{i=1}^{2p+1}B_{k_i}+(2p+1)\beta\), over all \(k_i\ge0\) with \(\sum_ik_i=k-1\);
- \(B_{k-j}+b_j+(2p(k-j)+1)\beta\), over \(1\le j\le k-1\);

and

\[B_k=b_k+\tau_{pk+1},\qquad s(K):=B_K+\beta.\tag{4.1}\]

\(s(K)\) depends only on \(K,p,d,A_0,\tau_{p+1},\tau_{2p+1},\dots,\tau_{Kp+1}\). The choice \((k_i)=(k-1,0,\dots,0)\) shows \((2p+2)A_0\le b_k\) and \(B_{k-1}\le b_k\le B_k\). So \(s\ge s(K)\) implies \(s\ge A+\beta\) for \(A=(2p+2)A_0\), \(b_k\), \(B_k\), for all \(k\le K\). (Example: \(s(1)=(2p+2)(A_0+2d+1)+\tau_{p+1}\).)

**Proposition 6.** Let \(K\ge1\) be an integer, \(\lambda\in\mathbb R\). There are maps \(\Phi_k\in\mathcal P_{pk+1}(B_k)\) (\(0\le k\le K\)), \(\Phi_0(z)=z\), and kernels \(g_k\in\mathcal K_{2pk+1}(b_k)\) (\(1\le k\le K\)), depending only on \(H,\lambda,p\), with the following property. Let \(\Omega_{k,n}(z)\) be the function \(\omega_n(z)\) of (2.4) belonging to \(g_k\) (with \(r=pk+1\)), and

\[\Phi=\sum_{k=0}^K\Phi_k,\quad\Omega_n(z)=E_n+\sum_{k=1}^K\Omega_{k,n}(z),\quad\mathcal R(z):=iD\Phi(z)[-i\Omega(z)z]-E\Phi(z)-\lambda F(\Phi(z)).\tag{4.2}\]

If \(w\) satisfies (W) with \(0<a<\mu\), \(s\ge s(K)\), then \(|||\mathcal R(z)|||_w\le C|||z|||_w^{2p(K+1)+1}\) for \(|||z|||_w\le1\).

*Proof.* Let \(\phi_k\) be the kernel of \(\Phi_k\), \(\phi_0=\delta\). Let \(1\le k\le K\) and suppose the objects of order \(<k\) are constructed. Put

\[G_k(z)=\lambda\sum_{k_1+\dots+k_{2p+1}=k-1}\mathbf F(\Phi_{k_1}(z),\dots,\Phi_{k_{2p+1}}(z))-\sum_{j=1}^{k-1}iD\Phi_{k-j}(z)[-i\Omega_j(z)z].\tag{4.3}\]

*Claim: \(G_k\) has the form (2.1) with \(r=pk+1\) and a (real) kernel \(g_k\in\mathcal K_{2pk+1}(b_k)\).*

*First sum.* Insert the series of \(\Phi_{k_i}(z)_m\), and of \(\overline{\Phi_{k_i}(z)_m}\) for \(i\ge p+2\). Since \(\phi_{k_i}\) is real, the latter is the same series with \(z\) and \(\bar z\) interchanged. The result is the composition of \(V\) with \(\phi_{k_1},\dots,\phi_{k_{2p+1}}\). It has \(\sum_i(2pk_i+1)=2pk+1\) inputs, and the number of \(z\)-factors minus the number of \(\bar z\)-factors is \((p+1)-p=1\). After a permutation of the inputs it has the form (2.1). Lemmas 1 and 3 give the exponent \((2p+2)A_0+\sum_iB_{k_i}+(2p+1)\beta\).

*Second sum.* \(\Omega_j(z)\) is a bounded real sequence (Lemma 5). By (2.3), \(iD\Phi_{k-j}(z)[-i\Omega_j(z)z]\) is a sum over the \(2p(k-j)+1\) input slots of \(\Phi_{k-j}\). In each term one of two replacements is made:

- a factor \(z_m\) is replaced by \(\Omega_{j,m}(z)z_m=G^{\rm res}_j(z)_m\);
- a factor \(\bar z_m\) is replaced by \(-\Omega_{j,m}(z)\bar z_m=-\overline{G_j^{\rm res}(z)_m}\), where the reality of \(\Omega_{j,m}\) is used.

So each term is \(\pm\) the composition of \(\phi_{k-j}\) with \(g_j^{\rm res}\in\mathcal K_{2pj+1}(b_j)\) in one slot and \(\delta\) in the others. It has \(2p(k-j)+2pj+1=2pk+1\) inputs, again one more \(z\) than \(\bar z\), and Lemma 3 gives the exponent \(B_{k-j}+b_j+(2p(k-j)+1)\beta\).

All these multiple series converge absolutely for \(z\in X_w\), by Lemma 4 applied first to the inner and then to the outer kernels. So the order of summation is irrelevant, and the claim is proved.

Now let \(\Omega_{k,n}\) be the function (2.4) for \(g_k\), and let \(\Phi_k\) be the map with kernel \(\phi_k=g_k^{\rm nr}/\Delta\). By Lemma 2, \(\Phi_k\in\mathcal P_{pk+1}(b_k+\tau_{pk+1})=\mathcal P_{pk+1}(B_k)\). By (2.3) with \(\theta=E\), the map \(iD\Phi_k(z)[-iEz]-E\Phi_k(z)\) has the kernel \(\Delta\phi_k=g_k^{\rm nr}\), so

\[iD\Phi_k(z)[-iEz]-E\Phi_k(z)=G_k(z)-\Omega_k(z)z.\tag{4.4}\]

Since \(\Omega_k(z)z=iD\Phi_0(z)[-i\Omega_k(z)z]\), (4.3) and (4.4) give for \(1\le k\le K\)

\[iD\Phi_k(z)[-iEz]+\sum_{j=1}^kiD\Phi_{k-j}(z)[-i\Omega_j(z)z]=E\Phi_k(z)+\lambda\!\!\sum_{k_1+\dots+k_{2p+1}=k-1}\!\!\mathbf F(\Phi_{k_1}(z),\dots,\Phi_{k_{2p+1}}(z)).\tag{4.5}\]

For \(k=0\), trivially \(iD\Phi_0(z)[-iEz]=E\Phi_0(z)\). Expand (4.2) and subtract these identities for \(k=0,\dots,K\):

\[\mathcal R(z)=\sum_{\substack{0\le l\le K,\ 1\le j\le K\\ l+j>K}}iD\Phi_l(z)[-i\Omega_j(z)z]\;-\;\lambda\sum_{\substack{0\le k_i\le K\\ k_1+\dots+k_{2p+1}\ge K}}\mathbf F(\Phi_{k_1}(z),\dots,\Phi_{k_{2p+1}}(z)).\tag{4.6}\]

These are finitely many terms. By (2.2), Lemma 4 and Lemma 5 they are bounded by \(C|||z|||_w^{2pl+2pj+1}\) and \(C|||z|||_w^{2p(\sum k_i+1)+1}\) respectively, hence by \(C|||z|||_w^{2p(K+1)+1}\) for \(|||z|||_w\le1\). \(\blacksquare\)

---

## 5. The change of variables

Fix \(K\), \(\lambda\), and \(w\) with (W), \(0<a<\mu\), \(s\ge s(K)\). Write \(|||\cdot|||=|||\cdot|||_w\), \(\mathcal B_\eta=\{z\in X_w:|||z|||<\eta\}\), \(\Psi=\Phi-\mathrm{id}=\Phi_1+\dots+\Phi_K\). By (2.2) there is \(C_1\) with

\[|||\Psi(z)|||\le C_1|||z|||^{2p+1},\qquad\|D\Psi(z)\|\le C_1|||z|||^{2p}\qquad(|||z|||\le1).\tag{5.1}\]

Fix \(\eta_0\in(0,1]\) with \(C_1\eta_0^{2p}\le\frac12\). On \(\mathcal B_{\eta_0}\) the map \(\Psi\) is \(\frac12\)-Lipschitz, so

\[|||\Phi(z)-\Phi(z')|||\le\tfrac32|||z-z'|||\qquad(z,z'\in\mathcal B_{\eta_0}),\tag{5.2}\]

and \(D\Phi(z)=1+D\Psi(z)\) is invertible (Neumann series) with \(\|D\Phi(z)^{-1}\|\le2\).

**Lemma 7.** (a) For \(c\in\mathcal B_{\eta_0/2}\) there is exactly one \(z=:\Phi^{-1}(c)\in\mathcal B_{\eta_0}\) with \(\Phi(z)=c\). Moreover \(|||z|||\le2|||c|||\), \(|||z-c|||\le C_1(2|||c|||)^{2p+1}\), and \(\Phi^{-1}\) is \(C^1\) on \(\mathcal B_{\eta_0/2}\).

(b) Let \(c\in C^1(J;X_w)\) solve (3.1) on an interval \(J\ni0\) with values in \(\mathcal B_{\eta_0/2}\). Then \(z(t)=\Phi^{-1}(c(t))\) satisfies

\[\dot z=-i\Omega(z)z+\rho(z),\quad\rho(z):=D\Phi(z)^{-1}[i\mathcal R(z)],\quad|||\rho(z)|||\le C_2|||z|||^{2p(K+1)+1},\tag{5.3}\]

\[e^{i\theta_n(t)}z_n(t)=z_n(0)+\int_0^te^{i\theta_n(s)}\rho_n(z(s))\,ds,\qquad\theta_n(t)=\int_0^t\Omega_n(z(s))\,ds\in\mathbb R,\tag{5.4}\]

\[\sum_nw(x_n)\big||z_n(t)|-|z_n(0)|\big|\le\Big|\int_0^t|||\rho(z(s))|||\,ds\Big|.\tag{5.5}\]

*Proof.* (a) Choose \(\eta\in(0,\eta_0)\) with \(|||c|||\le\eta/2\). The map \(z\mapsto c-\Psi(z)\) is a \(\frac12\)-contraction of the closed \(\eta\)-ball into itself, since \(|||\Psi(z)|||\le C_1\eta^{2p}\eta\le\eta/2\). This gives existence. \(\Phi\) is injective on \(\mathcal B_{\eta_0}\) because \(\Psi\) is \(\frac12\)-Lipschitz there. From \(|||z|||\le|||c|||+\frac12|||z|||\) we get \(|||z|||\le2|||c|||\), and then \(|||z-c|||=|||\Psi(z)|||\le C_1(2|||c|||)^{2p+1}\). The inverse is \(C^1\) by the inverse function theorem and uniqueness.

(b) By (3.1) and (4.2), \(iD\Phi(z)[\dot z]=i\dot c=E\Phi(z)+\lambda F(\Phi(z))=iD\Phi(z)[-i\Omega(z)z]-\mathcal R(z)\). Hence \(D\Phi(z)[\dot z+i\Omega(z)z]=i\mathcal R(z)\), and Proposition 6 gives (5.3). (5.4) is variation of constants in each component. As \(\theta_n\) is real, \(\big||z_n(t)|-|z_n(0)|\big|\le\big|\int_0^t|\rho_n(z(s))|ds\big|\). Multiply by \(w(x_n)\) and sum. \(\blacksquare\)

---

## 6. Proof of (i)

Let \(K\) be the least integer \(\ge1\) with \(2pK\ge M\), and \(s_*:=s(K)\). By (4.1) it depends only on \(M,p,d,A_0\) and the \(\tau_r\). Let \(w\) satisfy (W) with \(s=s_*\), and take \(C_1,C_2,\eta_0\) from Section 5. If \(u\) solves (NLS), so does \(\overline{u(-t)}\), because \(H\) has real matrix elements, and the moduli \(|\langle\cdot,\psi_n\rangle|\) are the same. So let \(t\ge0\). The case \(\delta=0\) is trivial.

Put \(C:=2C_14^{2p+1}+C_24^{2p(K+1)+1}\). Choose \(\delta_0\in(0,1]\) with \(4\delta_0<\eta_0\) and \(C\delta_0^{2p}\le\frac12\). Let \(0<\delta\le\delta_0\), and let \(T\) be the supremum of all \(t\in[0,\delta^{-M}]\) such that \(c\) exists in \(X_w\) on \([0,t]\) with \(|||c|||\le2\delta\) there. Then \(T>0\). For \(t\in[0,T)\) Lemma 7 applies, \(|||z(t)|||\le4\delta\), and

\[\sum_nw(x_n)\big||c_n(t)|-|c_n(0)|\big|\le|||c(t)-z(t)|||+\sum_nw(x_n)\big||z_n(t)|-|z_n(0)|\big|+|||z(0)-c(0)|||\]
\[\le2C_1(4\delta)^{2p+1}+\delta^{-M}C_2(4\delta)^{2p(K+1)+1}\le C\delta^{2p+1},\tag{6.1}\]

since \(2p(K+1)+1-M\ge2p+1\). In particular \(|||c(t)|||\le\delta+C\delta^{2p+1}\le\frac32\delta\) on \([0,T)\). Hence \(c\) exists in \(X_w\) near \(T\), and both bounds hold at \(T\) by continuity. If \(T<\delta^{-M}\), then \(|||c|||\le2\delta\) would hold slightly beyond \(T\), a contradiction. So \(T=\delta^{-M}\), and both claims of (i) hold for \(0\le t\le\delta^{-M}\). \(\blacksquare\)

---

## 7. Proof of (iii)

Let \(K\) be the least integer \(\ge1\) with \(2pK\ge N+2M\), and \(s_*:=s(K)\). Let \(w\) satisfy (W) with \(s=s_*\). Section 6 works verbatim with this larger \(K\). Take \(\delta_0\) from there, to be decreased finitely many times below. Let \(0<\delta\le\delta_0\) (for \(\delta=0\) take \(U=0\)), let \(c(t)\) be the coefficient sequence of \(u(t)\), and

\[\zeta:=\Phi^{-1}(c(0)),\quad|||\zeta|||\le2\delta,\qquad\tilde z_n(t):=e^{-i\Omega_n(\zeta)t}\zeta_n,\qquad U(t):=\sum_n\Phi(\tilde z(t))_n\psi_n\quad(t\in\mathbb R).\]

Then \(U(0)=u(0)\).

**Residual for all times.** The \(\Omega_n(\zeta)\) are real and bounded in \(n\). So \(\tilde z\in C^1(\mathbb R;X_w)\), \(|\tilde z_n(t)|=|\zeta_n|\), and \(|||\tilde z(t)|||=|||\zeta|||\le2\delta\) for all \(t\in\mathbb R\). Also \(\Omega(\tilde z(t))=\Omega(\zeta)\), because \(\Omega\) depends only on the moduli. Thus \(\dot{\tilde z}=-i\Omega(\tilde z)\tilde z\), and by (4.2) the coefficient sequence of \(iU_t-HU-\lambda|U|^{2p}U\) is

\[iD\Phi(\tilde z)[-i\Omega(\tilde z)\tilde z]-E\Phi(\tilde z)-\lambda F(\Phi(\tilde z))=\mathcal R(\tilde z(t)).\]

Its norm is \(\le C(2\delta)^{2p(K+1)+1}\le\delta^N\) for **all** real \(t\) if \(\delta_0\) is small, since \(2p(K+1)+1>N\).

**Almost periodicity.** Let \(\tilde z^{(L)}\) be \(\tilde z\) cut off to the indices \(n\le L\). Then \(\sup_{t\in\mathbb R}|||\tilde z(t)-\tilde z^{(L)}(t)|||=\sum_{n>L}w(x_n)|\zeta_n|\to0\). By (5.2), \(\Phi(\tilde z^{(L)}(t))\to\Phi(\tilde z(t))\) in \(X_w\), uniformly in \(t\in\mathbb R\). For fixed \(L\),

\[\Phi(\tilde z^{(L)}(t))=\sum_{k=0}^K\ \sum_{\text{entries of }\mathbf k,\mathbf l\ \le L}e^{-i(\sum_i\Omega_{k_i}(\zeta)-\sum_i\Omega_{l_i}(\zeta))t}\ \zeta_{k_1}\cdots\bar\zeta_{l_{pk}}\ \phi_k(\cdot\,;\mathbf k;\mathbf l)\]

is a finite sum of vectors of \(X_w\) times exponentials \(e^{i\alpha t}\), \(\alpha\in\mathbb R\) (\(\phi_k(\cdot;\mathbf k;\mathbf l)\in X_w\) by Lemma 4 with unit sequences). A uniform limit of such trigonometric polynomials is almost periodic in the sense of Bohr. So \(U\) is almost periodic with values in \(X_w\), and hence in \(\ell^2(\mathbb Z^d)\).

**Comparison with \(u\).** Let \(|t|\le\delta^{-M}\). By Section 6, \(|||c(s)|||\le2\delta\) and \(|||z(s)|||\le4\delta\) for \(|s|\le\delta^{-M}\), where \(z(s)=\Phi^{-1}(c(s))\), \(z(0)=\zeta\). Put \(\varepsilon:=C_2(4\delta)^{2p(K+1)+1}\), so \(|||\rho(z(s))|||\le\varepsilon\). By (5.5), \(\sum_nw(x_n)\big||z_n(s)|-|\zeta_n|\big|\le|s|\varepsilon\). By Lemma 5 (with \(\eta=4\delta\le1\)), \(\sup_n|\Omega_n(z(s))-\Omega_n(\zeta)|\le C\delta^{2p-1}|s|\varepsilon\), hence \(\sup_n|\theta_n(t)-\Omega_n(\zeta)t|\le C\delta^{2p-1}t^2\varepsilon\). By (5.4),

\[|||z(t)-\tilde z(t)|||\le|||\zeta|||\,\sup_n\big|e^{-i\theta_n(t)}-e^{-i\Omega_n(\zeta)t}\big|+|t|\varepsilon\le2\delta\cdot C\delta^{2p-1}t^2\varepsilon+|t|\varepsilon\le C'\delta^{-2M}\varepsilon\le C''\delta^{N+2p+1}.\]

By (5.2), \(|||u(t)-U(t)|||_w=|||\Phi(z(t))-\Phi(\tilde z(t))|||\le\frac32C''\delta^{N+2p+1}\le\delta^N\) if \(\delta_0\) is small. \(\blacksquare\)

---

## 8. Proof of (ii)

Let \(a_1=(a+a')/2\) and \(w_1(x)=e^{a_1|x|}\). It satisfies (W) with \(a_1\in(0,\mu)\) in place of \(a\), \(C_0=1\), and every \(s\). There are \(C_4,C_5\) depending only on \(H,a,a'\) with

\[\sum_xe^{a|x|}|v(x)|\le C_4|||v|||_{w_1},\qquad|||v|||_{w_1}\le C_5\sum_xe^{a'|x|}|v(x)|.\tag{8.1}\]

*First inequality.* Take \(\mu_1\in(a,\mu)\) in (P3). Then

\[\sum_xe^{a|x|}|\psi_n(x)|\le C[x_n]^{A_0}e^{a|x_n|}\sum_xe^{-(\mu_1-a)|x-x_n|}\le C_4e^{a_1|x_n|}.\]

Multiply by \(|\langle v,\psi_n\rangle|\) and sum over \(n\).

*Second inequality.* Take \(\mu_1\in(a_1,\mu)\) and use \([x_n]\le[x](1+|x-x_n|)\) and (0.1):

\[\sum_ne^{a_1|x_n|}|\psi_n(x)|\le C[x]^{A_0}e^{a_1|x|}\sum_n(1+|x-x_n|)^{A_0}e^{-(\mu_1-a_1)|x-x_n|}\le C'[x]^{A_0+\beta}e^{a_1|x|}\le C_5e^{a'|x|}.\]

Multiply by \(|v(x)|\) and sum over \(x\).

Set \(C_*:=2C_4C_5\). Given \(M\ge1\), \(R_0>0\), apply (i) with \(\lambda=+1\) and with \(\lambda=-1\), the weight \(w_1\), and \(M'=2p(M+1)\) in place of \(M\). Let \(\delta_0\) be the smaller of the two thresholds. Choose \(\lambda_0>0\) with

\[\lambda_0^{1/(2p)}C_5R_0\le\delta_0,\qquad\lambda_0\,(C_5R_0)^{2p(M+1)}\le1.\]

Let \(0<|\lambda|\le\lambda_0\) and \(0<\sum_xe^{a'|x|}|u(0,x)|\le R_0\). Then \(v:=|\lambda|^{1/(2p)}u\) solves \(iv_t=Hv+\operatorname{sgn}(\lambda)|v|^{2p}v\), and \(\delta:=|||v(0)|||_{w_1}\le|\lambda|^{1/(2p)}C_5R_0\le\delta_0\). Moreover \(\delta^{-M'}\ge|\lambda|^{-(M+1)}(C_5R_0)^{-2p(M+1)}\ge|\lambda|^{-M}\). So by (i), \(|||u(t)|||_{w_1}\le2|||u(0)|||_{w_1}\) for \(|t|\le|\lambda|^{-M}\), and (8.1) gives

\[\sum_xe^{a|x|}|u(t,x)|\le C_4\cdot2\cdot C_5\sum_xe^{a'|x|}|u(0,x)|.\]

If \(\lambda=0\), then \(|c_n(t)|=|c_n(0)|\) for all \(t\), and (8.1) gives the claim directly. \(u(0)=0\) is trivial. \(\blacksquare\)

---

## 9. Attack on the proof

1. **Loss of weight from the small divisors.**
   - *Attack:* (P4) only gives \(|\Delta|^{-1}\lesssim(1+\max)^{\tau}\), and the maximum may be attained at the output \(n\) or at the input that already carries the weight.
   - *Answer:* by (1.1) this is \(\le\sigma^\tau(1+D)^\tau\). \((1+D)^\tau\) is absorbed because the weight uses only the rate \(a<\mu\), while (1.2) holds for all \(\nu<\mu\); strictness of \(a<\mu\) is essential here. \(\sigma^\tau\le[x_{n_2}]^\tau\) is paid by \(w(x_{n_2})\) of a *second* input.
   - *Extreme cases:* if all centres are close together at distance \(R\), a coefficient \(\sim R^B\) meets \(w(R)^3/w(R)=w(R)^2\), which is fine for polynomial \(w\) of high degree. If one centre is far away, \(R^\tau e^{-\nu R}\) meets at most \(e^{aR}\).
   - The argument needs at least two inputs and would fail for a linear perturbation. Here all degrees are \(\ge2p+1\ge3\).

2. **Accumulation of losses.** \(b_k,B_k\) and the constants grow with \(k\), the constants in an uncontrolled way. But \(K\) is fixed by \(M\) (and \(N\)) before \(w\) is chosen. No exponential rate is lost, since each lemma returns (1.2) for every \(\nu<\mu\). For \(K\to\infty\) the proof says nothing about infinite times, and none are claimed.

3. **Convergence of all sums.**
   - Internal sums (Lemma 3) are centred at the external centre \(y\) nearest to the origin, so the factor \([y]^\beta\) from (P2) is again a power of \(\sigma\).
   - Arbitrarily many \(n\) with nearby or equal centres are allowed, because only (0.1) is used.
   - Sums over inputs and output are Lemma 4. Rearrangements are justified by absolute convergence.

4. **Resonances.** (P4) concerns multisets and allows repeated indices, so \(\Delta\ne0\) at every non-resonant index and nothing is divided by zero. Every resonant monomial is \(z_n\) times a product of \(|z_l|^2\). For \(p=1\), for example, \(\Omega_{1,n}(z)=\lambda\sum_l(2-\delta_{nl})V(n,n,l,l)|z_l|^2\).

5. **Signs and reality.** Conservation of \(|\tilde z_n|\) needs \(\Omega\) real. All kernels are real because \(\psi_n,\lambda,E_n\) are real; no Hamiltonian structure is used. The critical sign is \(i\,\overline{(-i\theta z)}=-\theta\bar z\) in (2.3). One-mode check: \(i\dot z=Ez+\lambda|z|^{2p}z\) gives \(\Omega=E+\lambda|z|^{2p}\), \(\Phi=\mathrm{id}\), as it should. Section 10 tests the full recursion.

6. **Number of steps.** (i) needs \(2p(K+1)+1-M\ge2p+1\), i.e. \(2pK\ge M\). (iii) needs \(2p(K+1)+1-2M>N\). The second \(M\) comes from the phase error, which is integrated twice.

7. **Order of quantifiers.**
   - \(K\) and \(s_*=s(K)\) come from \(M,(N),p,d,A_0,\tau_r\) only.
   - The kernels and their constants then depend on \(H,\lambda,p,K\).
   - Next comes \(w\), which enters only through \(a,C_0,c_0\), then \(C_1,C_2,\eta_0\), and finally \(\delta_0,C\). None of these depends on \(t,\delta,u\).
   - In (ii), \(C_*=2C_4C_5\) is fixed before \(M,R_0\), which only influence \(\lambda_0\). It does not even depend on \(p\).

8. **Bootstrap.** \(z(t)\) exists only while \(c(t)\) is small in \(X_w\). This is covered by the continuity argument, and the \(X_w\)-solution cannot end earlier because its norm would have to blow up. Boundedness of \(H\) is used here, since \(E\) must be bounded on \(X_w\).

9. **Almost periodicity with infinitely many frequencies.** No arithmetic property of the frequencies \(\Omega_n(\zeta)\) is needed, only the uniform approximation by finite trigonometric sums. That follows from \(\sum_nw(x_n)|\zeta_n|<\infty\) and the Lipschitz bound (5.2). \(U(0)=u(0)\) holds exactly, because \(\Phi\) is inverted exactly.

10. **Kernels are not unique for a given map.** The splitting into resonant and non-resonant parts is made for the explicitly constructed kernel, so uniqueness is never used.

11. **Is the theorem vacuous?** No. For \(H=V\) with i.i.d. \(V(x)\) uniform on \([0,1]\), (P1)–(P4) hold almost surely with \(\psi_n=\delta_{x_n}\), \(A_0=0\), \(\tau_r=2rd+2\). A fixed non-trivial divisor is \(<\kappa\) with probability \(\le2\kappa\); then use Borel–Cantelli.

I found no gap.

---

## 10. Experiments (not used in the proof)

I coded the recursion (4.3)–(4.4) for finite chains.

- **Order of \(\mathcal R\).** The measured slopes of \(|\mathcal R(z)|\) agree with \(2p(K+1)+1\) to within 0.01: 5, 7, 9 for \(p=1\), \(K=1,2,3\), and 9, 13 for \(p=2\), \(K=1,2\). This tests all signs and the bookkeeping.
- **True flow against \(U\)** (3 sites, \(p=1\), \(\delta=0.2\), \(t\le500\)): \(\sup|u-U|=5.2\cdot10^{-4},\ 9.5\cdot10^{-6},\ 3.6\cdot10^{-7}\) for \(K=1,2,3\).
- **Weighted action drift** (41-site Anderson chain, \(w=e^{|x|}\), \(t\le4000\)): \(6.98\cdot10^{-3},\ 8.46\cdot10^{-4},\ 1.05\cdot10^{-4}\) for \(\delta=1,\frac12,\frac14\), i.e. proportional to \(\delta^3=\delta^{2p+1}\).
- **Constant of Lemma 4 for \(\phi_1\)** (chains of 9 to 49 sites, 3 samples): it changed by a factor of less than 2, while the smallest divisor in the box fell by a factor of about 30 to 270.

The scripts are in `/tmp/nlscheck` on this machine.

---

## 11. Verdicts

- **(i): RECONSTRUCTED.** Complete proof as stated, with explicit \(s_*=s(K)\), \(K=\max(1,\lceil M/2p\rceil)\).
- **(ii): RECONSTRUCTED.** Complete proof as stated.
- **(iii): RECONSTRUCTED.** Complete proof as stated, with \(s_*=s(K)\), \(K=\lceil(N+2M)/2p\rceil\). \(U\) is even almost periodic in the norm \(|||\cdot|||_w\).
