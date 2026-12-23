# P412, dynamical part: blind reconstruction

Reconstructed by an independent AI worker on a separate machine from the statement alone (it opened no file of the repository and searched no literature), received 22 December 2026, 08:40 UTC. Verdict: **RECONSTRUCTED** (Theorem 1 (i)-(iv), Theorem 2 and the Corollary). Text as received.

# Blind reconstruction

**Verdict: RECONSTRUCTED.** Theorem 1 (i)–(iv), Theorem 2 and the Corollary are all proved below, and I know of no gap. I opened no repository file, did no web search, used no literature, and made no commits, pushes, pull requests or posts. Finished about 08:40 UTC.

## Route in short

1. With \(A=(\psi(n,m)\epsilon(m))\), \(H_u\) becomes \([h,A]+(W+u1_{n=m})A\) (entrywise product), and ell is the trace. So \(\mathrm{ell}(H_u\psi)=u\,\mathrm{ell}(\psi)\) on \(\ell^1\).
2. An eigenfunction \(H_u\psi=u\psi\) makes \(u\) a Rayleigh quotient of \(G_Q\). The vectors \(Q\psi\) for different \(u\) are orthogonal, which gives countability.
3. \(|\mathrm{ell}(\psi_t)|=1\) is conserved. If \(u\) is not an eigenvalue, the time average of \(e^{iut}\psi_t(n,n)\) tends to 0 at each \(n\), so ell must be carried by \(|n|>\rho\). In (iv), failure of the divergence forces \(\mathrm{ell}(P_u\delta_{(k,k)})=\epsilon(k)\), and Riesz representation in finite dimension allows this for only finitely many \(k\).
4. For Theorem 2, the Schur complement on the diagonal is comparable to a 1D Laplacian. So the spectral measure of \([u-\eta,u+\eta]\) is \(O(\eta^{1/2})\) and time averages are \(O(T^{-1/2})\) per site. The sites within \(cT^{1/2}\) therefore carry at most half of ell.
5. For the Corollary, \(\theta_2=\theta_1+1/2\) produces \(V(n)-V(m)\). Integrating the orthogonality from step 2 over \(\theta\) gives a countable \(E_*\).

---

# Complete write-up

## Statement (verbatim, line breaks mine)

```text
NOTATION. d >= 1; Delta is the sum over nearest neighbours on l^2(Z^d); |.| the l^1 norm;
eps(n) = (-1)^{n_1+...+n_d}; delta_{(k,k)} the unit vector at (k,k) in l^2(Z^d x Z^d).
V : Z^d -> R bounded, W : Z^d x Z^d -> R bounded with W(n,n) = 0 for all n, u in R.
On l^2(Z^d x Z^d) let

(H_u psi)(n,m) = sum_{|e|=1} [psi(n+e,m) + psi(n,m+e)] + (V(n) - V(m)) psi(n,m)
                 + W(n,m) psi(n,m) + u 1_{n=m} psi(n,m).

G = H_0 (u = 0, W included), Q = projection onto {n != m}, G_Q = QGQ on ran Q,
h = Delta + V on l^2(Z^d).

THEOREM 1. (i) For psi in l^1(Z^d x Z^d) put ell(psi) = sum_n eps(n) psi(n,n).
Then ell(e^{-itH_u} psi) = e^{-iut} ell(psi).
(ii) The set E(V,W) of all real u such that u is an eigenvalue of H_u (with an l^2
eigenfunction) is countable and contained in [min sigma(G_Q), max sigma(G_Q)].
(iii) Let u not in E(V,W), k in Z^d, g in C_c^infty(R) with g(u) = 1 (g = 1, no cutoff, is
also allowed), psi_t = e^{-itH_u} g(H_u) delta_{(k,k)}. Then for every rho > 0:
liminf_{T->infinity} (1/T) int_0^T sum_{|n|>rho} |psi_t(n,n)| dt >= 1, and for every p > d:
lim_{T->infinity} (1/T) int_0^T sum_n |n|^p |psi_t(n,n)|^2 dt = infinity.
(iv) If u is in E(V,W) but is an eigenvalue of H_u of finite multiplicity, the last
divergence holds for all k outside a finite set.

THEOREM 2. Let d = 1 and u > max sigma(G_Q) or u < min sigma(G_Q). Then there are
c, T_0 > 0 and c_p > 0 (p > 1) depending only on ||V||, ||W||, u and dist(u, sigma(G_Q))
such that for all k in Z and T >= T_0, with psi_t = e^{-itH_u} delta_{(k,k)}:
(1/T) int_0^T sum_{|n-k| >= c T^{1/2}} |psi_t(n,n)| dt >= 1/2 and
(1/T) int_0^T sum_n |n-k|^p |psi_t(n,n)|^2 dt >= c_p T^{(p-1)/2}.

COROLLARY. Two-particle almost Mathieu operator with contact interaction:
H(theta_1,theta_2) = Delta + lambda(v(n_1 omega+theta_1) + v(n_2 omega+theta_2))
+ u delta_{n_1 n_2} on l^2(Z^2), v = 2 cos 2 pi theta, lambda > 1, omega Diophantine,
theta_2 = theta_1 + 1/2. There is a countable set E_* of real numbers (depending on lambda,
omega) such that for every u not in E_* and almost every theta_1 the operator is not
dynamically localized: for every k, every p > 1 and every g in C_c^infty(R) with g(u) = 1,
sup_t sum_x |x|^p |<delta_x, e^{-itH} g(H) delta_{(k,k)}>|^2 = infinity.
```

## 0. Conventions and block structure

Inner products are linear in the second argument, and \(\|V\|,\|W\|\) are sup norms. \(P=1-Q\) is the projection onto the diagonal, and \(\operatorname{ran}P\) is identified with \(\ell^2(\mathbb Z^d)\) via \(f\leftrightarrow f(n)1_{n=m}\). Put \(N:=4d+2\|V\|+\|W\|+|u|\).

**(0.1)** \(H_u\) is bounded by \(N\) on \(\ell^1(\mathbb Z^{2d})\) and on \(\ell^2(\mathbb Z^{2d})\) (each of the \(4d\) shifts is an isometry on both), and self-adjoint on \(\ell^2\). Since \(\|\cdot\|_2\le\|\cdot\|_1\), for \(\psi\in\ell^1\) the exponential series of \(e^{-itH_u}\psi\) converges in both norms to the same element. So \(e^{-itH_u}\) maps \(\ell^1\) into itself and \(t\mapsto e^{-itH_u}\psi\in\ell^1\) is norm continuous.

**(0.2)** \(H_u=G+uP\). Let \(f\in\ell^2(\mathbb Z^d)=\operatorname{ran}P\). The potential of \(G\) vanishes on the diagonal, and one hop from the diagonal lands on \(|n-m|=1\). Hence \(PGf=0\), i.e. \(PGP=0\), and \(B:=QGP\) is given by

\[(Bf)(n,m)=1_{|n-m|=1}\,(f(n)+f(m)),\qquad \|Bf\|^2=\sum_n\sum_{|e|=1}|f(n)+f(n+e)|^2 .\]

For \(\psi=f+\phi\) with \(f=P\psi\), \(\phi=Q\psi\):

\[PH_u\psi=uf+B^*\phi,\qquad QH_u\psi=Bf+G_Q\phi .\]

\(B\) is injective on \(\ell^2\): \(Bf=0\) gives \(f(n+e)=-f(n)\), so \(|f|\) is constant, so \(f=0\).

## 1. Theorem 1 (i)

Let \(\psi\in\ell^1\). I claim \(\mathrm{ell}(H_u\psi)=u\,\mathrm{ell}(\psi)\). On the diagonal \(V(n)-V(m)\) and \(W\) vanish, so

\[\mathrm{ell}(H_u\psi)=\sum_{|e|=1}\sum_n\epsilon(n)\psi(n+e,n)+\sum_{|e|=1}\sum_n\epsilon(n)\psi(n,n+e)+u\,\mathrm{ell}(\psi),\]

with all sums absolutely convergent. In the first sum replace \(n\) by \(n-e\), use \(\epsilon(n-e)=-\epsilon(n)\), then replace \(e\) by \(-e\). It equals \(-\sum_{e}\sum_n\epsilon(n)\psi(n,n+e)\) and cancels the second sum.

(This is the hint. If \(A_\psi\) is the operator with kernel \(\psi(n,m)\epsilon(m)\), then \(A_{H_u\psi}=[h,A_\psi]+(W+u1_{n=m})A_\psi\), the last product being entrywise, and \(\mathrm{ell}(\psi)=\operatorname{tr}A_\psi\).)

\(\mathrm{ell}\) is a bounded functional on \(\ell^1\) and \(\mathrm{ell}(H_u^j\psi)=u^j\mathrm{ell}(\psi)\). Summing the exponential series gives (i). ∎

## 2. Theorem 1 (ii)

Let \(H_u\psi=u\psi\), \(0\ne\psi\in\ell^2\), \(f=P\psi\), \(\phi=Q\psi\). By (0.2), \(B^*\phi=0\) and \(Bf+G_Q\phi=u\phi\).

(a) \(\phi\neq0\): otherwise \(Bf=0\), so \(f=0\) and \(\psi=0\).

(b) \(\langle\phi,Bf\rangle=\langle B^*\phi,f\rangle=0\), so \(\langle\phi,G_Q\phi\rangle=u\|\phi\|^2\) with \(\phi\ne0\). Hence \(\min\sigma(G_Q)\le u\le\max\sigma(G_Q)\).

(c) Let also \(H_{u'}\psi'=u'\psi'\) with \(u'\ne u\), \(\phi'=Q\psi'\). Since \(G=H_u-uP\), we have \(G\psi=u\phi\) and likewise \(G\psi'=u'\phi'\). Therefore \(u\langle\phi',\phi\rangle=\langle\psi',G\psi\rangle=\langle G\psi',\psi\rangle=u'\langle\phi',\phi\rangle\), so

\[\langle\phi',\phi\rangle=0.\tag{2.1}\]

Choosing one \(\phi_u\) for each \(u\in E(V,W)\) gives an orthogonal family of nonzero vectors in a separable space. So \(E(V,W)\) is countable. ∎

## 3. Energy cutoffs and time averages

**Lemma 1.** If \(g\in C_c^\infty(\mathbb R)\) or \(g=1\), then \(g(H_u)\delta_{(k,k)}\in\ell^1\) and \(\mathrm{ell}(g(H_u)\delta_{(k,k)})=g(u)\epsilon(k)\).

*Proof.* \(g=1\) is trivial. Let \(x=(k,k)\), \(s\in\mathbb R\), \(R=2eN|s|\). \(H_u^j\delta_x\) is supported in \(|y-x|\le j\) and has \(\ell^1\) norm at most \(N^j\). Since \(j!\ge(j/e)^j\),

\[\sum_{|y-x|>R}|(e^{isH_u}\delta_x)(y)|\le\sum_{j>R}\frac{(N|s|)^j}{j!}\le\sum_{j>R}\Big(\frac{eN|s|}{j}\Big)^j\le\sum_{j\ge1}2^{-j}=1 .\]

By Cauchy–Schwarz and unitarity, the sum over \(|y-x|\le R\) is at most \(\#\{y\in\mathbb Z^{2d}:|y|\le R\}^{1/2}\le(2R+1)^d\). So \(\|e^{isH_u}\delta_x\|_1\le C(1+|s|)^d\). Write \(g(E)=\int\hat g(s)e^{isE}ds\) with \(\hat g\) a Schwartz function. Then \(g(H_u)\delta_x=\int\hat g(s)e^{isH_u}\delta_x\,ds\) converges absolutely in \(\ell^1\), and by (i) \(\mathrm{ell}(g(H_u)\delta_x)=\int\hat g(s)e^{isu}ds\;\mathrm{ell}(\delta_x)=g(u)\epsilon(k)\). ∎

Now let \(g(u)=1\) and \(\psi_t=e^{-itH_u}g(H_u)\delta_{(k,k)}\). By Lemma 1 and (i), \(\psi_t\in\ell^1\), continuously in \(t\), and \(e^{iut}\,\mathrm{ell}(\psi_t)=\epsilon(k)\) for all \(t\). Put \(\bar\psi_T=\frac1T\int_0^Te^{iut}\psi_t\,dt\) (integral in \(\ell^1\)). Then

\[\mathrm{ell}(\bar\psi_T)=\epsilon(k).\tag{3.1}\]

By the spectral theorem \(\bar\psi_T=\Phi_T(H_u-u)g(H_u)\delta_{(k,k)}\), where \(\Phi_T(x)=\frac1T\int_0^Te^{-itx}dt\) satisfies \(|\Phi_T|\le1\) and \(\Phi_T\to1_{\{0\}}\) pointwise. With \(P_u:=1_{\{u\}}(H_u)\) this gives

\[\bar\psi_T\to P_ug(H_u)\delta_{(k,k)}=P_u\delta_{(k,k)}\quad\text{in }\ell^2,\ T\to\infty.\tag{3.2}\]

Split (3.1) at any finite set \(F\subset\mathbb Z^d\) of diagonal sites. Using \(|\sum_{n\notin F}\epsilon(n)\bar\psi_T(n,n)|\le\frac1T\int_0^T\sum_{n\notin F}|\psi_t(n,n)|dt\), we get

\[\frac1T\int_0^T\sum_{n\notin F}|\psi_t(n,n)|\,dt\ \ge\ 1-\sum_{n\in F}|\bar\psi_T(n,n)|.\tag{3.3}\]

For \(p>d\) put \(m_p(t)=\sum_n|n|^p|\psi_t(n,n)|^2\in[0,\infty]\) and \(\kappa_\rho=\sum_{|n|>\rho}|n|^{-p}\), which is finite and tends to \(0\) as \(\rho\to\infty\).

## 4. Theorem 1 (iii)

\(u\notin E(V,W)\) means \(P_u=0\), so \(\bar\psi_T(n,n)\to0\) for every \(n\) by (3.2). Then (3.3) with \(F=\{|n|\le\rho\}\) gives \(\liminf_T\frac1T\int_0^T\sum_{|n|>\rho}|\psi_t(n,n)|dt\ge1\).

By Cauchy–Schwarz in \(n\) and then in \(t\), \(\frac1T\int_0^T\sum_{|n|>\rho}|\psi_t(n,n)|dt\le\big(\kappa_\rho\,\frac1T\int_0^Tm_p\,dt\big)^{1/2}\). So \(\liminf_T\frac1T\int_0^Tm_p\,dt\ge1/\kappa_\rho\) for every \(\rho\). Let \(\rho\to\infty\). ∎

## 5. Theorem 1 (iv)

Let \(\dim\operatorname{ran}P_u<\infty\) and \(v_k:=P_u\delta_{(k,k)}\). Let \(\mathcal K\) be the set of \(k\in\mathbb Z^d\) for which \(\sum_n|v_k(n,n)|<\infty\) and \(\sum_n\epsilon(n)v_k(n,n)=\epsilon(k)\). It does not depend on \(p\) or \(g\).

*Step 1: if the divergence fails for \(k\) (some \(p>d\), some \(g\)), then \(k\in\mathcal K\).* There are \(M<\infty\) and \(T_j\to\infty\) with \(\frac1{T_j}\int_0^{T_j}m_p\,dt\le M\). Since \(|\bar\psi_T(n,n)|^2\le\frac1T\int_0^T|\psi_t(n,n)|^2dt\), we get \(\sum_n|n|^p|\bar\psi_{T_j}(n,n)|^2\le M\), hence \(\sum_{|n|>\rho}|\bar\psi_{T_j}(n,n)|\le(\kappa_\rho M)^{1/2}\) for all \(j,\rho\). By (3.2) \(\bar\psi_{T_j}(n,n)\to v_k(n,n)\) for each \(n\), and by Fatou \(v_k\) obeys the same tail bound. So \(v_k\) has summable diagonal, and by the uniform tails and (3.1) \(\sum_n\epsilon(n)v_k(n,n)=\lim_j\sum_n\epsilon(n)\bar\psi_{T_j}(n,n)=\epsilon(k)\).

*Step 2: \(\mathcal K\) is finite.* Let \(S=\operatorname{span}\{v_k:k\in\mathcal K\}\subset\operatorname{ran}P_u\). It is finite dimensional and all its elements have summable diagonal. So \(L(v)=\sum_n\epsilon(n)v(n,n)\) is a linear functional on \(S\), and \(L=\langle\eta,\cdot\rangle\) for some \(\eta\in S\). For \(k\in\mathcal K\), since \(P_u\eta=\eta\),

\[\epsilon(k)=L(v_k)=\langle\eta,P_u\delta_{(k,k)}\rangle=\langle\eta,\delta_{(k,k)}\rangle=\overline{\eta(k,k)} .\]

So \(\#\mathcal K=\sum_{k\in\mathcal K}|\eta(k,k)|^2\le\|\eta\|^2<\infty\). ∎

## 6. Theorem 2

Let \(d=1\), \(\delta:=\operatorname{dist}(u,\sigma(G_Q))>0\), \(\Lambda:=|u|+4+2\|V\|+\|W\|\). Then \(\delta\le\|u-G_Q\|\le\Lambda\).

**Step 1 (resolvent).** For \(0<\eta\le\delta\) and all \(k\in\mathbb Z\),

\[|\langle\delta_{(k,k)},(H_u-u-i\eta)^{-1}\delta_{(k,k)}\rangle|\le(\Lambda/\eta)^{1/2}.\tag{6.1}\]

Let \(z=u+i\eta\), \(\Psi=(H_u-z)^{-1}\delta_{(k,k)}\), \(f=P\Psi\), \(\phi=Q\Psi\). By (0.2), \((u-z)f+B^*\phi=\delta_k\) and \(Bf+(G_Q-z)\phi=0\). Eliminating \(\phi=(z-G_Q)^{-1}Bf\):

\[-i\eta f+B^*(z-G_Q)^{-1}Bf=\delta_k .\]

Let \(\sigma=+1\) if \(u>\max\sigma(G_Q)\), \(\sigma=-1\) if \(u<\min\sigma(G_Q)\), and \(S:=\sigma(u-G_Q)\), so \(\delta\le S\le\Lambda\). Then \((z-G_Q)^{-1}=(\sigma S+i\eta)^{-1}=(\sigma S-i\eta)(S^2+\eta^2)^{-1}\). Pairing with \(f\),

\[\overline{f(k)}=\sigma\langle Bf,S(S^2+\eta^2)^{-1}Bf\rangle-i\eta\big(\|f\|^2+\langle Bf,(S^2+\eta^2)^{-1}Bf\rangle\big).\]

Since \(\eta\le\delta\le S\), \(S(S^2+\eta^2)^{-1}\ge(2S)^{-1}\ge(2\Lambda)^{-1}\). Real and imaginary parts give

\[|f(k)|\ge\tfrac1{2\Lambda}\|Bf\|^2,\qquad |f(k)|\ge\eta\|f\|^2.\tag{6.2}\]

Let \(\tilde f=\epsilon f\) and \(\|\nabla\tilde f\|^2=\sum_n|\tilde f(n+1)-\tilde f(n)|^2\). By (0.2), \(\|Bf\|^2=2\sum_n|f(n)+f(n+1)|^2=2\|\nabla\tilde f\|^2\). Telescoping \(|\tilde f|^2\) from \(k\) to \(+\infty\) and from \(-\infty\) to \(k\),

\[2|\tilde f(k)|^2\le\sum_{n\in\mathbb Z}|\tilde f(n+1)-\tilde f(n)|\,(|\tilde f(n+1)|+|\tilde f(n)|)\le2\|\nabla\tilde f\|\,\|\tilde f\| .\]

With (6.2), \(|f(k)|^2\le\|\nabla\tilde f\|\|f\|\le(\Lambda|f(k)|)^{1/2}(|f(k)|/\eta)^{1/2}\), i.e. \(|f(k)|\le(\Lambda/\eta)^{1/2}\). As \(f(k)=\langle\delta_{(k,k)},\Psi\rangle\), this is (6.1).

**Step 2 (spectral measure).** Let \(\mu_k\) be the spectral measure of \(H_u\) and \(\delta_{(k,k)}\), a probability measure. For \(|x-u|\le\eta\) we have \(\frac{\eta}{(x-u)^2+\eta^2}\ge\frac1{2\eta}\). So for \(\eta\le\delta\), (6.1) gives \(\mu_k([u-\eta,u+\eta])\le2\eta\,\mathrm{Im}\langle\delta_{(k,k)},(H_u-u-i\eta)^{-1}\delta_{(k,k)}\rangle\le2(\Lambda\eta)^{1/2}\). For \(\eta>\delta\), \(\mu_k\le1\le(\eta/\delta)^{1/2}\). Hence

\[\mu_k([u-\eta,u+\eta])\le C_1\eta^{1/2}\quad(\eta>0,\ k\in\mathbb Z),\qquad C_1:=\max\{2\Lambda^{1/2},\delta^{-1/2}\}.\tag{6.3}\]

**Step 3 (time averages).** Here \(g=1\), so \(\bar\psi_T=\Phi_T(H_u-u)\delta_{(k,k)}\), and \(|\Phi_T(x)|\le h_T(x):=\min\{1,\frac2{T|x|}\}\). By Cauchy–Schwarz in the functional calculus, the layer-cake formula and (6.3), for all \(n,k\in\mathbb Z\),

\[|\bar\psi_T(n,n)|\le\Big(\int h_T(x-u)\,d\mu_n\Big)^{1/2}\Big(\int h_T(x-u)\,d\mu_k\Big)^{1/2},\]

\[\int h_T(x-u)\,d\mu_j=\int_0^1\mu_j\big(\{|x-u|\le\tfrac2{Ts}\}\big)ds\le C_1\int_0^1\Big(\frac2{Ts}\Big)^{1/2}ds=2\sqrt2\,C_1T^{-1/2}.\]

So \(|\bar\psi_T(n,n)|\le C_2T^{-1/2}\) with \(C_2:=2\sqrt2\,C_1\).

**Step 4 (first claim).** Put \(c:=1/(8C_2)\), \(T_0:=64C_2^2\), \(R:=cT^{1/2}\). For \(T\ge T_0\) we have \(R\ge1\) and \(C_2T^{-1/2}\le\frac18\). At most \(2R+1\) integers satisfy \(|n-k|<R\). By (3.3) with \(F=\{|n-k|<R\}\),

\[\frac1T\int_0^T\sum_{|n-k|\ge R}|\psi_t(n,n)|dt\ge1-(2cT^{1/2}+1)C_2T^{-1/2}\ge1-\tfrac14-\tfrac18\ge\tfrac12 .\]

**Step 5 (second claim).** For \(p>1\) and \(R\ge1\), \(\sum_{|j|\ge R}|j|^{-p}\le\frac{2p}{p-1}R^{1-p}\). By Cauchy–Schwarz in \(n\) and \(t\), Step 4 gives

\[\tfrac14\le\frac{2p}{p-1}R^{1-p}\cdot\frac1T\int_0^T\sum_n|n-k|^p|\psi_t(n,n)|^2dt ,\]

which is the claim with \(c_p=\frac{p-1}{8p}c^{\,p-1}\). The constants \(c,T_0\) depend only on \(\Lambda,\delta\), and \(c_p\) only on \(\Lambda,\delta,p\). ∎

## 7. Corollary

Since \(v(\theta+\frac12)=-v(\theta)\), the operator with \(\theta_1=\theta\), \(\theta_2=\theta+\frac12\) is \(H_u=:H_u(\theta)\) with \(d=1\), \(W=0\), \(V=V_\theta\), \(V_\theta(n)=\lambda v(n\omega+\theta)\). Let \(\theta\in\mathbb T=\mathbb R/\mathbb Z\) and \(P_{u,\theta}=1_{\{u\}}(H_u(\theta))\).

*Measurability.* \(\theta\mapsto H_u(\theta)\) is norm continuous and \(P_{u,\theta}=\text{s-}\lim_{j\to\infty}e^{-j(H_u(\theta)-u)^2}\). So \(\theta\mapsto\|P_{u,\theta}\delta_x\|^2=\langle\delta_x,P_{u,\theta}\delta_x\rangle\) is Borel. For \(x\in X:=\{(n,m):n\ne m\}\) and \(u\in\mathbb R\) put \(\tau_x(u)=\int_{\mathbb T}\|P_{u,\theta}\delta_x\|^2d\theta\).

*Claim: \(\sum_{i=1}^r\tau_x(u_i)\le1\) for distinct reals \(u_1,\dots,u_r\) and \(x\in X\).* Fix \(\theta\). Let \(\Pi_i\) be the projection onto the closure of \(Q\operatorname{ran}P_{u_i,\theta}\). By (2.1) the \(\Pi_i\) are mutually orthogonal, so \(\sum_i\Pi_i\le1\). \(QP_{u_i,\theta}Q\) is self-adjoint, at most \(1\), with range in \(\operatorname{ran}\Pi_i\), so \(QP_{u_i,\theta}Q\le\Pi_i\). Hence \(\sum_i\|P_{u_i,\theta}\delta_x\|^2=\sum_i\langle\delta_x,QP_{u_i,\theta}Q\delta_x\rangle\le1\). Integrate over \(\theta\).

So for each \(x\in X\) and \(j\in\mathbb N\) at most \(j\) values of \(u\) have \(\tau_x(u)\ge1/j\), and \(E_*:=\bigcup_{x\in X}\{u:\tau_x(u)>0\}\) is countable. It depends only on \(\lambda,\omega\).

Let \(u\notin E_*\). For a.e. \(\theta\), \(P_{u,\theta}\delta_x=0\) for all \(x\in X\), i.e. \(P_{u,\theta}Q=0\), hence \(QP_{u,\theta}=0\). Then every \(\psi\in\ker(H_u(\theta)-u)\) has \(Q\psi=0\), so \(\psi=0\) by 2(a). Thus \(u\notin E(V_\theta,0)\) for a.e. \(\theta\). For each such \(\theta\), Theorem 1 (iii) with \(d=1\) applies to all \(k\), all \(p>1\) and all \(g\in C_c^\infty(\mathbb R)\) with \(g(u)=1\). Since \(|(n,n)|=2|n|\ge|n|\),

\[\sup_t\sum_x|x|^p|\psi_t(x)|^2\ \ge\ \sup_T\frac1T\int_0^T\sum_n|n|^p|\psi_t(n,n)|^2dt=\infty .\]

∎ (\(\lambda>1\) and the Diophantine condition are not used.)

## 8. Remarks (not needed for the proofs)

1. **Uniform exceptional set.** In (iv) the exceptional finite set can be taken independent of \(p\) and \(g\) (Section 5).

2. **Sharpness.** The exclusion of \(E(V,W)\) in (iii) and the finite multiplicity in (iv) cannot be dropped.
   - *Example.* Take \(d=1\), \(V=0\), \(a>4\), \(W(n,m)=u+a\,\mathrm{sgn}(n-m)\) for \(n\ne m\), \(W(n,n)=0\). Then \(H_u-u=\Delta\otimes1+1\otimes\Delta+a\,\mathrm{sgn}(n-m)\). On functions \(e^{iK(n+m)/2}\varphi(n-m)\) it acts as \(h_K=t\Delta+a\,\mathrm{sgn}(r)\) on \(\ell^2(\mathbb Z)\), \(t=2\cos(K/2)\).
   - *Spectrum in the gap.* The essential spectrum of \(h_K\) lies in \(|E|\ge a-4\). For \(|E|<a-4\), \(t\ne0\), an \(\ell^2\) solution of \(h_K\varphi=E\varphi\) is \(\varphi(0)z_+^{r}\) for \(r\ge0\) and \(\varphi(0)z_-^{|r|}\) for \(r\le0\), with \(2tz_\pm=(E\mp a)\pm\sqrt{(E\mp a)^2-4t^2}\). The equation at \(r=0\), \(t(z_++z_-)=E\), holds iff \((E-a)^2=(E+a)^2\), i.e. iff \(E=0\) (for \(t=0\) this is obvious). So \(u\) is an isolated eigenvalue of \(H_u\) of infinite multiplicity.
   - *Consequence.* If \(\operatorname{supp}g\subset(u-(a-4),u+(a-4))\) and \(g(u)=1\), then \(g(H_u)=P_u\) and \(\psi_t=e^{-iut}g(H_u)\delta_{(k,k)}\). Its modulus is constant in time and has all polynomial moments (proof of Lemma 1 with weights \(|y-x|^q\)). So both conclusions of (iii) fail for every \(k\).
   - *On (ii).* Here \(\sigma(G_Q)=u\pm a+[-4,4]\) does not contain \(u\), so the interval in (ii) cannot be replaced by \(\sigma(G_Q)\).

3. **Numerical sanity checks** (finite boxes; random \(V,W\) in the first three):
   - The law (i) holds to \(10^{-13}\) for \(d=1,2\).
   - The bound (6.1) holds, with the left side about 0.27 of the right side for \(\eta\) from 0.1 to 0.003.
   - \(T^{1/2}\max_n|\bar\psi_T(n,n)|\) stays near 1.2 for \(T=10,30,100\), before the wave reaches the box edge.
   - In the example of Remark 2, a box of side \(L=61\) has exactly \(L\) eigenvalues in the gap, all equal to \(u\) to \(10^{-6}\).

Only textbook facts are used: the spectral theorem, Fourier inversion, Cauchy–Schwarz, Fatou, and Riesz representation in finite dimension.